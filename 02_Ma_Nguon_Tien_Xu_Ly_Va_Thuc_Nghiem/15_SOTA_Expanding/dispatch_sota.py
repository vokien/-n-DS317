"""Run the paper benchmark with separate CPU and GPU slot limits."""
import argparse
import csv
import getpass
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean
from urllib.parse import parse_qs, urlsplit

import msvcrt

ROOT = Path(__file__).resolve().parent
C3 = ROOT.parent / "14_C3_Four_Horizons"
sys.path.insert(0, str(C3))
import watch_kaggle as queue

queue.ROOT = ROOT
queue.STATE = ROOT / "dispatch_state.json"
SCORE_COLUMNS = ("mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae")
SEEDS = {42, 100, 999}
RECHECK = 900
MAX_JOB_SECONDS = 13 * 3600
ACCOUNT = "tuankietquach"
ADDITIONAL_ACCOUNT = "locdovan211"
SECOND_ADDITIONAL_ACCOUNT = "locdovan"
TEMP_ACCOUNTS = (ACCOUNT, ADDITIONAL_ACCOUNT, SECOND_ADDITIONAL_ACCOUNT)
KIEN_SLOTS = {"kienvo134": 5, "kien1344": 4}
CPU_SLOTS = {**KIEN_SLOTS, ADDITIONAL_ACCOUNT: 5, SECOND_ADDITIONAL_ACCOUNT: 5}
LIMITS = {(ACCOUNT, "cpu"): 5, (ACCOUNT, "gpu"): 1,
          ("kienvo134", "gpu"): 1, (ADDITIONAL_ACCOUNT, "gpu"): 1,
          ("kien1344", "gpu"): 1, (SECOND_ADDITIONAL_ACCOUNT, "gpu"): 1,
          **{(account, "cpu"): count for account, count in CPU_SLOTS.items()}}
default_command = queue.command


def account_command(tokens):
    def command(account, *args):
        if account != ACCOUNT and args[:2] == ("push", "-p"):
            metadata = json.loads((Path(args[2]) / "kernel-metadata.json").read_text(encoding="utf8"))
            if metadata["enable_gpu"]:
                args += ("--accelerator", "NvidiaTeslaT4")
        if account not in TEMP_ACCOUNTS:
            return default_command(account, *args)
        env = dict(os.environ, PYTHONIOENCODING="utf8", KAGGLE_API_TOKEN=tokens[account])
        return subprocess.run(
            ["kaggle", "kernels", *args], capture_output=True, text=True,
            encoding="utf8", errors="replace", env=env, timeout=150,
        )
    return command


def initialize():
    if queue.STATE.is_file():
        return json.loads(queue.STATE.read_text(encoding="utf8"))
    jobs = json.loads((ROOT / "queue.json").read_text(encoding="utf8"))
    archive = next((ROOT.parents[1] / "05_Output_Cac_Notebook").glob("12_Tai_Lap*"))
    summary, = archive.rglob("optuna_sota_summary.csv")
    with summary.open(encoding="utf8", newline="") as handle:
        refs = {row["Model"]: float(row["Sec"]) for row in csv.DictReader(handle)}
    for job in jobs:
        observed = sum(refs[name] for name in job["models"])
        # Original Q1 used 70% Fit. Fold f uses about f quarters and 80% Fit.
        estimated = round(observed * job["fold"] * 0.8 / 0.7 * 1.20 + 600)
        job.update(predicted_runtime_sec=estimated, pushed_at=None, check_at=None,
                   last_api_check=None, source_evidence={
                       "summary": summary.relative_to(ROOT.parents[1]).as_posix(),
                       "q1_model_sec": {name: refs[name] for name in job["models"]},
                       "assumption": "Scale CPU refit by train quarter count and fit fraction; add 20% and 600 seconds.",
                   })
    queue.manifest_save(jobs)
    return jobs


def reconcile(jobs):
    for account in sorted({job["account"] for job in jobs if job["status"] == "submitting"}):
        def references():
            result = queue.api(account, "list", "--mine", "--search",
                               "ds317-sota-exp", "--page-size", "50", "--csv")
            if result.returncode:
                raise RuntimeError(f"Cannot reconcile {account} on Kaggle")
            return {row["ref"]: row for row in csv.DictReader(result.stdout.splitlines())
                    if row.get("ref")}

        refs = references()
        unresolved = [job for job in jobs if job["status"] == "submitting"
                      and job["account"] == account and job["slug"] not in refs]
        if unresolved:
            time.sleep(15)
            refs.update(references())
        for job in jobs:
            if job["status"] != "submitting" or job["account"] != account:
                continue
            entry = refs.get(job["slug"])
            if entry is None:
                job["status"] = "pending"
                queue.manifest_save(jobs)
                queue.emit(f"ABSENT_AFTER_RECHECK {job['slug']}")
                continue
            stamp = entry.get("lastRunTime")
            pushed = time.time()
            if stamp:
                dt = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                pushed = dt.timestamp()
            job.update(status="submitted", pushed_at=pushed,
                       check_at=pushed + job["predicted_runtime_sec"])
            queue.manifest_save(jobs)


def record_recommit(jobs, url):
    parsed = urlsplit(url)
    path = parsed.path.removeprefix("/code/").strip("/")
    versions = parse_qs(parsed.query).get("scriptVersionId", [])
    if parsed.scheme != "https" or parsed.hostname != "www.kaggle.com" or len(versions) != 1:
        raise ValueError("Expected a Kaggle notebook version URL")
    version_id = int(versions[0])
    job, = (item for item in jobs if item["slug"] == path)
    observed = time.time()
    if job.get("script_version_id") != version_id:
        job.update(status="submitted", notebook_url=url, script_version_id=version_id,
                   pushed_at=observed, check_at=observed + job["predicted_runtime_sec"],
                   last_api_check=None, pushed_at_basis="manual recommit reported by user")
        queue.manifest_save(jobs)
    queue.emit(f"RECOMMITTED {job['slug']} scriptVersionId={version_id} "
               f"check_at={queue.show(job['check_at'])}")


def save_plan(jobs):
    queue.manifest_save(jobs)
    path = ROOT / "queue.json"
    fields = ("folder", "slug", "account", "dependency", "fold", "seed", "profile", "models", "device")
    plan = [{key: job[key] for key in fields} | {"status": "pending"} for job in jobs]
    stage = path.with_suffix(".tmp")
    stage.write_text(json.dumps(plan, indent=2), encoding="utf8")
    stage.replace(path)


def enable_gpu(jobs, account, allow_transfer=False):
    if any(job["account"] == account and job["device"] == "gpu"
           and job["status"] in {"pending", "submitting", "submitted"} for job in jobs):
        return
    candidates = [job for job in jobs if job["device"] == "cpu"
                  and job["status"] == "pending" and job["profile"].startswith("dl-")
                  and (allow_transfer or job["account"] == account)]
    if not candidates:
        return
    job = max(candidates, key=lambda item: item["predicted_runtime_sec"])
    path = ROOT / job["folder"] / "kernel-metadata.json"
    metadata = json.loads(path.read_text(encoding="utf8"))
    slug = f"{account}/{job['slug'].split('/', 1)[1]}"
    metadata.update(id=slug, enable_gpu=True)
    stage = path.with_suffix(".tmp")
    stage.write_text(json.dumps(metadata, indent=2), encoding="utf8")
    stage.replace(path)
    job.update(account=account, slug=slug, device="gpu")
    save_plan(jobs)
    queue.emit(f"GPU_ASSIGNED {job['slug']}")


def redistribute_pending(jobs, extra_accounts=()):
    slots = {**KIEN_SLOTS, **{account: CPU_SLOTS[account] for account in extra_accounts}}
    movable = set(slots) | {ACCOUNT} if extra_accounts else {ACCOUNT}
    assigned = {
        account: sum(job["predicted_runtime_sec"] for job in jobs
                     if job["account"] == account and job["status"] in {"submitted", "submitting"})
        for account in slots
    }
    pending = [job for job in jobs if job["status"] == "pending" and job["account"] in movable]
    for job in sorted(pending, key=lambda item: -item["predicted_runtime_sec"]):
        account = min(slots, key=lambda name: assigned[name] / slots[name])
        slug = f"{account}/{job['slug'].split('/', 1)[1]}"
        path = ROOT / job["folder"] / "kernel-metadata.json"
        metadata = json.loads(path.read_text(encoding="utf8"))
        metadata.update(id=slug, enable_gpu=False)
        stage = path.with_suffix(".tmp")
        stage.write_text(json.dumps(metadata, indent=2), encoding="utf8")
        stage.replace(path)
        job.update(account=account, slug=slug, device="cpu")
        assigned[account] += job["predicted_runtime_sec"]
    save_plan(jobs)
    queue.emit(f"REDISTRIBUTED jobs={len(pending)}")


def fill(jobs):
    c3_jobs = json.loads((C3 / "dispatch_state.json").read_text(encoding="utf8"))
    available = True
    for (account, device), limit in LIMITS.items():
        used = sum(job["account"] == account and job["device"] == device
                   and job["status"] == "submitted" for job in jobs)
        if account in KIEN_SLOTS and device == "cpu":
            used += sum(job["account"] == account
                        and job["status"] in {"pending", "submitting", "submitted"}
                        for job in c3_jobs)
        for job in jobs:
            if used >= limit:
                break
            if (job["account"] == account and job["device"] == device
                    and job["status"] == "pending"):
                if not queue.push(job, jobs):
                    available = False
                    break
                used += 1
    return available


def path_for(job):
    return ROOT / "results" / job["folder"] / "metrics.csv"


def collect(job):
    path = path_for(job)
    result = queue.api(job["account"], "output", job["slug"], "-p", str(path.parent),
                       "--file-pattern", r"^metrics\.csv$")
    if result.returncode or not path.is_file():
        raise RuntimeError(f"Missing metrics from {job['slug']}")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    expected = {(name, split) for name in job["models"] for split in ("Eval", "Eval_C3")}
    actual = {(row["candidate"], row["split"]) for row in rows}
    if not (len(rows) == len(expected) and actual == expected and all(
        int(row["seed"]) == job["seed"] and row["fold"] == f'Fold_{job["fold"]}'
        for row in rows
    )):
        raise ValueError(f"Unexpected output rows in {path}")


def report(jobs):
    rows = {}
    identities = {}
    for job in jobs:
        if job["status"] != "collected":
            continue
        with path_for(job).open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["split"] != "Eval_C3":
                    continue
                seed = int(row["seed"])
                key = (row["fold"], seed)
                identity = row["eval_sha256"]
                if identities.setdefault(key, identity) != identity:
                    raise ValueError(f"Different Eval rows between model groups: {key}")
                rows.setdefault((row["fold"], row["candidate"]), {})[seed] = row
    c3_rows = {}
    for path in (C3 / "results").glob("blend-*/metrics.csv"):
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["split"] == "Eval" and row["candidate"] in ("blend_mae_log", "blend_macro_hours"):
                    c3_rows.setdefault((row["fold"], row["candidate"]), {})[int(row["seed"])] = row
    models = list(dict.fromkeys(name for job in jobs for name in job["models"]))
    lines = ["# Tái lập mô hình bài báo trên ba fold", "",
             "MAE theo giờ trên các dòng Eval chung với C3. Tính riêng theo seed rồi lấy "
             "trung bình đều seed 42, 100, 999. Cột gộp dùng trực tiếp các dòng có ETA 0–168h. "
             "Cấu hình mô hình lấy từ Optuna Q1 và giữ cố định. Ridge của stacking học trên Val_Cal."]
    labels = {"blend_mae_log": "C3 + XGBoost · MAE log",
              "blend_macro_hours": "C3 + XGBoost · MAE bốn khoảng"}
    for fold_n in (1, 2, 3):
        fold = f"Fold_{fold_n}"
        lines.extend(["", f"## Fold {fold_n}", "",
                      "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |",
                      "|---|---:|---:|---:|---:|---:|"])
        for model in [*labels, *models]:
            group = (c3_rows if model in labels else rows).get((fold, model), {})
            name = labels.get(model, model)
            missing = SEEDS - set(group)
            if missing:
                name += " · thiếu seed " + ", ".join(map(str, sorted(missing)))
                values = ["Chưa đủ"] * len(SCORE_COLUMNS)
            elif model in labels and any(
                identities.get((fold, seed)) != group[seed]["eval_sha256"] for seed in SEEDS
            ):
                name += " · chưa xác nhận cùng dòng Eval"
                values = ["Chưa đối chiếu"] * len(SCORE_COLUMNS)
            else:
                values = [f"{mean(float(group[seed][col]) for seed in SEEDS):.3f}"
                          .replace(".", ",") for col in SCORE_COLUMNS]
            lines.append("| " + " | ".join([name, *values]) + " |")
    destination = ROOT / "results" / "tong_hop_mae.md"
    destination.parent.mkdir(exist_ok=True)
    stage = destination.with_suffix(".tmp")
    stage.write_text("\n".join(lines) + "\n", encoding="utf8")
    stage.replace(destination)


def run(jobs, tokens):
    started = time.monotonic()
    next_fill = 0
    while True:
        now = time.time()
        due = [job for job in jobs
               if job["status"] == "submitted" and job["check_at"] <= now]
        if due:
            with ThreadPoolExecutor(max_workers=2) as pool:
                states = list(pool.map(queue.status, due))
            for job, observed in zip(due, states):
                checked = time.time()
                job["last_api_check"] = checked
                if observed == "COMPLETE":
                    job["status"] = "complete"
                    queue.emit(f"COMPLETE {job['slug']}")
                elif observed in {"RUNNING", "QUEUED"} and checked - job["pushed_at"] < MAX_JOB_SECONDS:
                    job["check_at"] = checked + RECHECK
                else:
                    job["status"] = "failed"
                    queue.emit(f"FAILED {job['slug']} ({observed})")
                queue.manifest_save(jobs)
        if time.time() >= next_fill:
            next_fill = time.time() + (60 if fill(jobs) else RECHECK)
        completed = [job for job in jobs if job["status"] == "complete"]
        for job in completed:
            collect(job)
            job["status"] = "collected"
            queue.manifest_save(jobs)
            queue.emit(f"COLLECTED {job['slug']}")
        if completed:
            report(jobs)
        for account in tuple(tokens):
            if all(job["status"] in {"collected", "failed"}
                   for job in jobs if job["account"] == account):
                tokens.pop(account)
                queue.emit(f"TEMP_CREDENTIAL_RELEASED account={account}")
        active = [job for job in jobs if job["status"] == "submitted"]
        waiting = sum(job["status"] == "pending" for job in jobs)
        if not (active or waiting):
            report(jobs)
            failures = [job["slug"] for job in jobs if job["status"] != "collected"]
            if failures:
                raise RuntimeError(f"Results incomplete: {failures}")
            queue.emit("ALL_RESULTS_COLLECTED next=0s")
            return
        next_event = min([job["check_at"] for job in active]
                         + ([next_fill] if waiting else []))
        wait = max(0, next_event - time.time())
        counts = {account: sum(job["account"] == account for job in active)
                  for account in (ACCOUNT, *CPU_SLOTS)}
        queue.emit(f"SOTA active={counts} pending={waiting} "
                   f"elapsed={time.monotonic()-started:.0f}s next={wait:.0f}s")
        while (remaining := next_event - time.time()) > 0:
            time.sleep(min(remaining, 60))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--recommit-url")
    parser.add_argument("--move-pending-to-kien", action="store_true")
    parser.add_argument("--add-loc-account", action="store_true")
    parser.add_argument("--add-locdovan-account", action="store_true")
    parser.add_argument("--use-kien-gpu", action="store_true")
    parser.add_argument("--use-loc-gpu", action="store_true")
    parser.add_argument("--fill-extra-gpus", action="store_true")
    parser.add_argument("--kien1344-open-cpu-slots", type=int, choices=(1, 2))
    parser.add_argument("--kienvo134-open-cpu-slots", type=int, choices=(1, 2, 3))
    args = parser.parse_args()
    with (ROOT / ".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        jobs = initialize()
        if args.recommit_url:
            record_recommit(jobs, args.recommit_url)
        if args.move_pending_to_kien:
            redistribute_pending(jobs)
        if args.add_loc_account:
            redistribute_pending(jobs, (ADDITIONAL_ACCOUNT,))
        if args.add_locdovan_account:
            redistribute_pending(jobs, (ADDITIONAL_ACCOUNT, SECOND_ADDITIONAL_ACCOUNT))
        if args.use_kien_gpu:
            enable_gpu(jobs, "kienvo134")
        if args.use_loc_gpu:
            enable_gpu(jobs, ADDITIONAL_ACCOUNT)
        if args.fill_extra_gpus:
            enable_gpu(jobs, "kien1344", allow_transfer=True)
            enable_gpu(jobs, SECOND_ADDITIONAL_ACCOUNT, allow_transfer=True)
        accounts = {job["account"] for job in jobs if job["status"] not in {"collected", "failed"}}
        tokens = {account: getpass.getpass(f"Kaggle token for {account}: ").strip()
                  for account in TEMP_ACCOUNTS if account in accounts}
        if any(not value for value in tokens.values()):
            raise ValueError("Missing Kaggle token for temporary account")
        queue.command = account_command(tokens)
        reconcile(jobs)
        for account, slots in (("kien1344", args.kien1344_open_cpu_slots),
                               ("kienvo134", args.kienvo134_open_cpu_slots)):
            if not slots:
                continue
            pending = [job for job in jobs if job["account"] == account
                       and job["device"] == "cpu" and job["status"] == "pending"]
            if len(pending) < slots:
                transfers = [job for job in jobs if job["account"] != account
                             and job["device"] == "cpu" and job["status"] == "pending"]
                for job in transfers[:slots - len(pending)]:
                    slug = f"{account}/{job['slug'].split('/', 1)[1]}"
                    metadata_path = ROOT / job["folder"] / "kernel-metadata.json"
                    metadata = json.loads(metadata_path.read_text(encoding="utf8"))
                    metadata["id"] = slug
                    stage = metadata_path.with_suffix(".tmp")
                    stage.write_text(json.dumps(metadata, indent=2), encoding="utf8")
                    stage.replace(metadata_path)
                    job.update(account=account, slug=slug)
                    pending.append(job)
                save_plan(jobs)
            for job in pending[:slots]:
                if not queue.push(job, jobs):
                    break
        report(jobs)
        run(jobs, tokens)
