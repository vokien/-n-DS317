import csv
import os
import re
import statistics
import subprocess
import time

from build_experiments import FEATURES, OWNER, ROOT, build

RESULTS = ROOT / "results"

def kaggle(*args):
    return subprocess.run(
        ["kaggle", *args], text=True, encoding="utf8", errors="replace",
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180,
        env={**os.environ, "PYTHONIOENCODING": "utf8"},
    )

def slug(job):
    return f"{OWNER}/ds317-c3-xgb-{job}"

def push(job):
    result = kaggle("kernels", "push", "-p", str(ROOT / job))
    print(result.stdout, flush=True)
    return result.returncode == 0 and "successfully pushed" in result.stdout.lower()

def collect(job):
    folder = RESULTS / job
    folder.mkdir(parents=True, exist_ok=True)
    result = kaggle("kernels", "output", slug(job), "-p", str(folder), "--force")
    print(result.stdout, flush=True)
    if result.returncode:
        return False
    return (folder / "metrics.csv").is_file()

def score(job, candidate):
    with (RESULTS / job / "metrics.csv").open(newline="") as file:
        rows = [r for r in csv.DictReader(file)
                if r["split"] == "Val_ES" and r["candidate"] == candidate]
    if len({(r["seed"], r["fold"]) for r in rows}) != 9 or len(rows) != 9:
        raise ValueError(f"Incomplete validation grid: {job}")
    return statistics.mean(float(r["macro_mae"]) for r in rows)

def main():
    start = time.monotonic()
    running = set()
    complete = set()
    failed = set()
    errors = {}
    for job in FEATURES:
        if push(job):
            running.add(job)
        else:
            failed.add(job)
    while running:
        for job in sorted(running.copy()):
            result = kaggle("kernels", "status", slug(job))
            status = result.stdout.strip()
            elapsed = int(time.monotonic() - start)
            print(f"[{time.strftime('%H:%M:%S')}] PID={os.getpid()} "
                  f"{status} elapsed={elapsed}s next=30s", flush=True)
            if re.search(r"\bCOMPLETE\b", status, re.I) and not result.returncode:
                if collect(job):
                    complete.add(job)
                    running.remove(job)
                    print(f"RESULT_READY {job}", flush=True)
                    continue
                errors[job] = errors.get(job, 0) + 1
            elif re.search(r"\b(ERROR|CANCELLED|FAILED)\b", status, re.I):
                if not result.returncode:
                    collect(job)
                    failed.add(job)
                    running.remove(job)
                    continue
                errors[job] = errors.get(job, 0) + 1
            elif result.returncode:
                errors[job] = errors.get(job, 0) + 1
            if errors.get(job, 0) >= 4 or elapsed >= 28800:
                failed.add(job)
                running.remove(job)
        if set(FEATURES) <= complete and "objective" not in (
            running | complete | failed
        ):
            candidates = {
                job: score(job, "c3_baseline" if job == "calibration" else job)
                for job in FEATURES
            }
            winner = min(candidates, key=candidates.get)
            print(f"M3_SELECTED {winner}: {candidates}", flush=True)
            build("objective", FEATURES[winner])
            if push("objective"):
                running.add("objective")
            else:
                failed.add("objective")
        if running:
            time.sleep(30)
    print(f"COMPLETE={sorted(complete)} FAILED={sorted(failed)}", flush=True)
    if failed:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
