"""Fill the history queue, then check only at estimated completion times."""
import csv
import json
import os
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE = ROOT / "dispatch_state.json"
ACCOUNTS = ("kienvo134", "kien1344")
RECHECK = 600
TOKEN = (Path.home() / ".kaggle/profiles/kien1344/access_token").read_text(
    encoding="utf8"
).strip()


def emit(message):
    print(f"[{datetime.now():%H:%M:%S}] PID={os.getpid()} {message}",
          flush=True)


def kaggle(owner, *args):
    env = dict(os.environ, PYTHONIOENCODING="utf8")
    env.pop("KAGGLE_API_TOKEN", None)
    if owner == "kien1344":
        env["KAGGLE_API_TOKEN"] = TOKEN
    return subprocess.run(
        ["kaggle", *args], env=env, capture_output=True,
        text=True, encoding="utf8", errors="replace", timeout=180,
    )


def save(jobs):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(jobs, indent=2), encoding="utf8")
    tmp.replace(STATE)


def estimate(folder):
    seed = folder.name.rsplit("-", 1)[-1]
    logs = ROOT.parent / "12_C3_ETA" / "results" / f"history-hour-{seed}"
    times = [
        float(t) for log in logs.glob("*.log")
        for t in re.findall(r'"time":\s*([\d.]+)', log.read_text(encoding="utf8"))
    ]
    if not times:
        raise ValueError(f"Missing completed reference log for {seed}")
    # Allow processing overhead from the longer rolling window.
    return round(max(times) * 1.10)


def initialize():
    jobs = []
    queue = json.loads((ROOT / "queue.json").read_text(encoding="utf8"))
    for item in queue["jobs"]:
        if item.get("requires"):
            raise ValueError("This dispatcher is scoped to independent jobs")
        folder = ROOT / Path(item["folder"]).name
        meta = json.loads((folder / "kernel-metadata.json").read_text(
            encoding="utf8"
        ))
        if meta["enable_gpu"] or not meta["is_private"]:
            raise ValueError(f"Unexpected execution settings: {folder.name}")
        jobs.append(dict(folder=folder.name, slug=meta["id"],
                         owner=meta["id"].split("/")[0],
                         seconds=estimate(folder), state="pending"))
    for owner in ACCOUNTS:
        result = kaggle(owner, "kernels", "list", "--mine", "--search",
                        "ds317-c3-history", "--page-size", "50", "--csv")
        if result.returncode:
            raise RuntimeError(f"Cannot reconcile Kaggle account {owner}")
        refs = {row["ref"]: row for row in csv.DictReader(
            result.stdout.splitlines()
        )}
        for job in jobs:
            entry = refs.get(job["slug"])
            if job["owner"] != owner or not entry:
                continue
            stamp = entry.get("lastRunTime", "")
            started = datetime.fromisoformat(stamp).replace(
                tzinfo=timezone.utc
            ).timestamp() if stamp else time.time()
            job.update(state="submitted", due=started + job["seconds"])
            emit(f"EXISTS {job['slug']} eta={show(job['due'])}")
    save(jobs)
    return jobs


def show(stamp):
    return datetime.fromtimestamp(stamp).strftime("%H:%M:%S")


def push(job, jobs):
    result = kaggle(job["owner"], "kernels", "push", "-p",
                    str(ROOT / job["folder"]))
    info = result.stdout + result.stderr
    if not result.returncode and "successfully pushed" in info.lower():
        job.update(state="submitted", due=time.time() + job["seconds"])
        save(jobs)
        emit(f"PUSHED {job['slug']} eta={show(job['due'])}")
        return True
    emit(f"PUSH_DEFERRED {job['slug']} {info.strip()[-500:]}")
    return False


def initial_fill(jobs):
    for owner in ACCOUNTS:
        used = sum(j["state"] == "submitted" and j["owner"] == owner
                   for j in jobs)
        for job in jobs:
            if used >= 5:
                break
            if job["owner"] == owner and job["state"] == "pending":
                if not push(job, jobs):
                    break
                used += 1


def run_watcher(jobs):
    while pending := [j for j in jobs if j["state"] == "pending"]:
        owners = {j["owner"] for j in pending}
        candidates = [j for j in jobs if j["owner"] in owners
                      and j["state"] == "submitted"]
        if not candidates:
            raise RuntimeError("No submitted notebook can release a slot")
        job = min(candidates, key=lambda item: item["due"])
        wait = max(0, job["due"] - time.time())
        emit(f"WAIT {job['slug']} check={show(job['due'])} in={wait:.0f}s")
        time.sleep(wait)
        result = kaggle(job["owner"], "kernels", "status", job["slug"])
        info = result.stdout + result.stderr
        if not result.returncode and re.search(r"\bCOMPLETE\b", info):
            job["state"] = "complete"
            save(jobs)
            emit(f"COMPLETE {job['slug']}")
            next_job = next(j for j in pending if j["owner"] == job["owner"])
            time.sleep(5)
            if not push(next_job, jobs):
                emit("Slot refill deferred; keeping job in queue")
                job.update(state="submitted", due=time.time() + RECHECK)
                save(jobs)
        elif not result.returncode and re.search(r"\b(ERROR|CANCELLED)\b", info):
            job["state"] = "failed"
            save(jobs)
            emit(f"FAILED {job['slug']}")
        else:
            if "429" in info:
                attempts = job.get("rate_limits", 0) + 1
                job["rate_limits"] = attempts
                if attempts > 4:
                    raise RuntimeError("Kaggle still returns 429 after backoff")
                job["due"] = time.time() + max(RECHECK, 120 * 2**attempts)
            else:
                job["rate_limits"] = 0
                job["due"] = time.time() + RECHECK
            save(jobs)
            emit(f"RECHECK {job['slug']} at={show(job['due'])}")
    emit("ALL_NOTEBOOKS_SUBMITTED")


if __name__ == "__main__":
    existing = STATE.is_file()
    state = json.loads(STATE.read_text(encoding="utf8")) if existing else initialize()
    if not existing:
        initial_fill(state)
    run_watcher(state)
