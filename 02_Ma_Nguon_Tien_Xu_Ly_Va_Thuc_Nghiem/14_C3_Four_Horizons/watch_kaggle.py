"""Dispatch the DS317 four-horizon jobs and collect their final metrics."""
import argparse
import csv
import json
import os
import random
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import msvcrt

ROOT = Path(__file__).resolve().parent
STATE = ROOT / "dispatch_state.json"
ACCOUNTS = ("kienvo134", "kien1344")
SLOTS = 4
RECHECK = 600
MAX_RUN = 7 * 3600
MAX_QUEUE = 10 * 3600
CLIENT_ZONE = timezone(timedelta(hours=7))


def emit(message):
    print(f"[{datetime.now(CLIENT_ZONE):%H:%M:%S}] PID={os.getpid()} {message}", flush=True)


def manifest_save(jobs):
    temporary = STATE.with_suffix(".tmp")
    temporary.write_text(json.dumps(jobs, indent=2), encoding="utf8")
    temporary.replace(STATE)


def command(account, *args):
    env = dict(os.environ, PYTHONIOENCODING="utf8")
    env.pop("KAGGLE_API_TOKEN", None)
    if account == "kien1344":
        token_file = Path.home() / ".kaggle/profiles/kien1344/access_token"
        env["KAGGLE_API_TOKEN"] = token_file.read_text(encoding="utf8").strip()
    return subprocess.run(
        ["kaggle", "kernels", *args], capture_output=True, text=True,
        encoding="utf8", errors="replace", env=env, timeout=150,
    )


def api(account, *args, retry_transport=True):
    for attempt in range(3):
        try:
            result = command(account, *args)
        except subprocess.TimeoutExpired:
            if not retry_transport or attempt == 2:
                raise RuntimeError(f"{account}: {args[0]} timed out") from None
            time.sleep(60 * 2 ** attempt)
            continue
        message = result.stdout + result.stderr
        if "429" in message or "too many requests" in message.lower():
            if attempt == 2:
                raise RuntimeError(f"{account}: Kaggle still returns HTTP 429 after backoff")
            header = re.search(r"retry-after\s*[:=]\s*(\d+)", message, re.I)
            delay = max(int(header[1]) if header else 0, 120 * 2 ** attempt)
            delay += random.uniform(5, 25)
            emit(f"BACKOFF account={account} http=429 next={delay:.0f}s")
            time.sleep(delay)
            continue
        if (result.returncode and retry_transport
                and re.search(r"\b50[0234]\b|timed out|connection reset", message, re.I)
                and attempt < 2):
            time.sleep(60 * 2 ** attempt)
            continue
        return result
    raise AssertionError("Unreachable")


def estimate(job):
    kind, seed = job["folder"].split("-")
    refs = ROOT.parent / "10_C3_Parallel" / "results" / f"c10-{seed}"
    log, = refs.glob("*.log")
    timestamps = re.findall(r'"time"\s*:\s*([\d.]+)', log.read_text(encoding="utf8"))
    if not timestamps or not (refs / "metrics.csv").is_file():
        raise ValueError(f"No completed CPU checkpoint trace for seed {seed}")
    actual = max(map(float, timestamps))
    factor = 1.25 if kind == "gps" else 1.12
    return round(actual * factor), {
        "log": log.relative_to(ROOT.parent).as_posix(),
        "observed_sec": round(actual), "multiplier": factor,
    }


def reconcile(jobs):
    for account in ACCOUNTS:
        result = api(account, "list", "--mine", "--search",
                     "ds317-c3-four", "--page-size", "50", "--csv")
        if result.returncode:
            raise RuntimeError(f"{account}: unable to list notebook references")
        refs = {row["ref"]: row for row in csv.DictReader(result.stdout.splitlines())
                if row.get("ref")}
        for job in jobs:
            if job["account"] != account or job["status"] not in {"pending", "submitting"}:
                continue
            if job["slug"] not in refs:
                if job["status"] == "submitting":
                    raise RuntimeError(f"Ambiguous prior push for {job['slug']}")
                continue
            stamp = refs[job["slug"]].get("lastRunTime")
            start = datetime.fromisoformat(stamp.replace("Z", "+00:00")) if stamp else None
            if start is not None and start.tzinfo is None:
                start = start.replace(tzinfo=timezone.utc)
            pushed = start.timestamp() if start else time.time()
            job.update(status="submitted", pushed_at=pushed,
                       check_at=pushed + job["predicted_runtime_sec"])
        manifest_save(jobs)


def push(job, jobs):
    job["status"] = "submitting"
    manifest_save(jobs)
    result = api(job["account"], "push", "-p", str(ROOT / job["folder"]),
                 retry_transport=False)
    response = result.stdout + result.stderr
    if not result.returncode and "successfully pushed" in response.lower():
        pushed = time.time()
        job.update(status="submitted", pushed_at=pushed,
                   check_at=pushed + job["predicted_runtime_sec"])
        manifest_save(jobs)
        emit(f"PUSHED {job['slug']} check_at={show(job['check_at'])} "
             f"predicted_runtime={job['predicted_runtime_sec']}s")
        return True
    if re.search(r"concurren|maximum.*(session|kernel)|quota|too many.*(session|kernel)",
                 response, re.I):
        job["status"] = "pending"
        manifest_save(jobs)
        emit(f"CAPACITY {job['slug']}")
        return False
    # Persist the ambiguous state so a restart reconciles before retrying.
    raise RuntimeError(f"Push {job['slug']} unconfirmed: {response.strip()[-500:]}")


def first_fill(jobs):
    for account in ACCOUNTS:
        used = sum(job["account"] == account and job["status"] == "submitted"
                   for job in jobs)
        for job in jobs:
            if used >= SLOTS:
                break
            if job["account"] == account and job["status"] == "pending":
                if not push(job, jobs):
                    break
                used += 1


def show(timestamp):
    return datetime.fromtimestamp(timestamp, CLIENT_ZONE).isoformat(timespec="seconds")


def status(job):
    result = api(job["account"], "status", job["slug"])
    if result.returncode:
        raise RuntimeError(f"Status {job['slug']} failed (exit {result.returncode})")
    match = re.search(
        r"\b(COMPLETE|RUNNING|QUEUED|ERROR|CANCELLED|CANCELED)\b",
        result.stdout + result.stderr, re.I,
    )
    if not match:
        raise RuntimeError(f"Unknown Kaggle status for {job['slug']}")
    return match[1].upper()


def download(job):
    dest = ROOT / "results" / job["folder"]
    path = dest / "metrics.csv"
    if not path.is_file():
        result = api(job["account"], "output", job["slug"], "-p", str(dest),
                     "--file-pattern", r"^(metrics\.csv|blend_weights\.json)$")
        if not path.is_file():
            detail = (result.stdout + result.stderr).strip()[-400:]
            raise RuntimeError(f"Metrics download failed: {job['slug']}: {detail}")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    seed = job["folder"].rsplit("-", 1)[-1]
    expected = {f"Fold_{n}" for n in range(1, 4)}
    eval_rows = [row for row in rows if row["split"] == "Eval"]
    by_candidate = {}
    for row in eval_rows:
        if row["seed"] != seed or not row["eval_sha256"]:
            raise ValueError(f"Unexpected Eval identity: {path}")
        by_candidate.setdefault(row["candidate"], []).append(row["fold"])
    count = 5 if job["folder"].startswith("blend-") else 2
    if len(by_candidate) != count or any(
        len(folds) != 3 or set(folds) != expected for folds in by_candidate.values()
    ):
        raise ValueError(f"Incomplete fold outputs: {path}")


def watch(jobs):
    started = time.monotonic()
    while True:
        active = [job for job in jobs if job["status"] == "submitted"]
        pending = [job for job in jobs if job["status"] == "pending"]
        to_download = [job for job in jobs if job["status"] == "complete"]
        for job in to_download:
            download(job)
            job["status"] = "collected"
            manifest_save(jobs)
            emit(f"COLLECTED {job['slug']}")
        if not active:
            if pending or any(job["status"] != "collected" for job in jobs):
                raise RuntimeError("Queue requires intervention; see dispatch_state.json")
            emit("ALL_RESULTS_COLLECTED next=0s")
            return
        due = min(job["check_at"] for job in active)
        wait = max(0, due - time.time())
        emit(f"WAIT active={len(active)} pending={len(pending)} "
             f"check_at={show(due)} elapsed={time.monotonic()-started:.0f}s next={wait:.0f}s")
        while (wait := due - time.time()) > 0:
            time.sleep(min(wait, 60))
        batch = [job for job in active if job["check_at"] <= time.time()]
        with ThreadPoolExecutor(max_workers=2) as pool:
            states = list(pool.map(status, batch))
        for job, observed in zip(batch, states):
            now = time.time()
            job["last_api_check"] = now
            if observed == "COMPLETE":
                job["status"] = "complete"
                manifest_save(jobs)
                emit(f"COMPLETE {job['slug']}")
                for replacement in pending:
                    if replacement["status"] == "pending" and replacement["account"] == job["account"]:
                        push(replacement, jobs)
                        break
            elif observed in {"RUNNING", "QUEUED"}:
                if now - job["pushed_at"] >= MAX_RUN or time.monotonic() - started >= MAX_QUEUE:
                    raise RuntimeError(f"Deadline reached after checking {job['slug']}: {observed}")
                job["check_at"] = now + RECHECK
                manifest_save(jobs)
            else:
                job["status"] = "failed"
                manifest_save(jobs)
                raise RuntimeError(f"{job['slug']}: Kaggle reports {observed}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("submit", "submit-pending-kienvo134", "watch"))
    args = parser.parse_args()
    with (ROOT / ".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        if STATE.is_file():
            jobs = json.loads(STATE.read_text(encoding="utf8"))
        else:
            jobs = json.loads((ROOT / "queue.json").read_text(encoding="utf8"))
            for job in jobs:
                seconds, evidence = estimate(job)
                job.update(predicted_runtime_sec=seconds, source_evidence=evidence,
                           pushed_at=None, check_at=None, last_api_check=None)
            manifest_save(jobs)
        if args.mode == "submit":
            reconcile(jobs)
            first_fill(jobs)
            emit("INITIAL_DISPATCH_DONE")
        elif args.mode == "submit-pending-kienvo134":
            reconcile(jobs)
            for job in jobs:
                if job["account"] == "kienvo134" and job["status"] == "pending":
                    if not push(job, jobs):
                        break
        else:
            watch(jobs)


if __name__ == "__main__":
    main()
