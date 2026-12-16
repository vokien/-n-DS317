"""Submit RF shards, collect their predictions, and rebuild the original Eval metrics."""
import argparse
import csv
import getpass
import json
import math
import msvcrt
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import re
import sys
import subprocess
import time

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "14_C3_Four_Horizons"))
import watch_kaggle as api

api.ROOT = ROOT
api.STATE = ROOT / "rf-shards-state.json"
RESULTS = ROOT / "results"
CANONICAL = RESULTS / "rf-f3-s999" / "metrics.csv"


def initialize(manifest):
    if api.STATE.is_file():
        return json.loads(api.STATE.read_text(encoding="utf8"))
    jobs = json.loads(manifest.read_text(encoding="utf8"))
    sibling_times = []
    for seed in ("42", "100"):
        path = RESULTS / f"rf-f3-s{seed}" / "metrics.csv"
        with path.open(encoding="utf-8-sig", newline="") as handle:
            sibling_times.append(next(float(row["fit_predict_sec"]) for row in csv.DictReader(handle)
                                      if row["split"] == "Eval"))
    for job in jobs:
        estimate = math.ceil(max(sibling_times) * (job["stop"] - job["start"]) / 350 + 2400)
        job.update(predicted_runtime_sec=estimate, source_evidence=sibling_times)
    api.manifest_save(jobs)
    return jobs


def collect(job):
    folder = RESULTS / job["folder"]
    path = folder / "rf_shard.npz"
    if not path.is_file():
        outcome = api.api(job["account"], "output", job["slug"], "-p", str(folder),
                          "--file-pattern", r"^rf_shard\.npz$")
        if not path.is_file():
            raise RuntimeError((outcome.stdout + outcome.stderr).strip()[-350:])
    with np.load(path, allow_pickle=False) as data:
        meta = json.loads(data["metadata"].item())
        if (meta["start"], meta["stop"], meta["fold"], meta["seed"]) != (
            job["start"], job["stop"], "Fold_3", 999
        ):
            raise ValueError(f"Unexpected shard metadata: {path}")
        assert np.isfinite(data["prediction"]).all()


def merge(jobs):
    import hashlib

    target = None
    sum_log_predictions = None
    identity = None
    total = 0
    timings = []
    expected = None
    for prefix, job in enumerate(sorted(jobs, key=lambda item: item["start"])):
        with np.load(RESULTS / job["folder"] / "rf_shard.npz", allow_pickle=False) as data:
            metadata = json.loads(data["metadata"].item())
            pair = metadata["eval_sha256"], metadata["target_sha256"]
            prediction = data["prediction"]
            assert metadata["start"] == total
            count = metadata["stop"] - metadata["start"]
            timings.append(metadata["seconds"])
            if prefix == 0:
                expected = pair
                identity = pair[0]
                target = data["target"]
                assert hashlib.sha256(target.tobytes()).hexdigest() == pair[1]
                sum_log_predictions = np.zeros_like(prediction, dtype=np.float64)
            assert pair == expected
            assert prediction.shape == target.shape
            sum_log_predictions += prediction * count
            total += count
    assert total == 350
    reference = RESULTS / "gbdt-f3-s999" / "metrics.csv"
    if reference.is_file():
        with reference.open(encoding="utf-8-sig", newline="") as handle:
            reference_hashes = {row["eval_sha256"] for row in csv.DictReader(handle)
                                if row["split"] == "Eval"}
        if reference_hashes != {identity}:
            raise ValueError("RF shards and the existing C3 Fold 3 seed 999 use different Eval rows")
    prediction = np.maximum(0.0, np.expm1(np.clip(sum_log_predictions / total, -20, 10))).astype(np.float32)
    error = np.abs(target - prediction.astype(np.float64))
    masks = [(target >= 0) & (target <= 24), (target > 24) & (target <= 48),
             (target > 48) & (target <= 72), (target > 72) & (target <= 168)]
    pooled = (target >= 0) & (target <= 168)
    values = dict(seed=999, fold="Fold_3", candidate="RandomForest",
                  fit_predict_sec=sum(timings), eval_sha256=identity, n_all=len(target))
    for index, mask in enumerate(masks, 1):
        values[f"mae_h{index}"] = error[mask].mean()
        values[f"n_h{index}"] = int(mask.sum())
    values.update(pooled_mae=error[pooled].mean(), mae_all=error.mean())
    CANONICAL.parent.mkdir(parents=True, exist_ok=True)
    tmp = CANONICAL.with_suffix(".tmp")
    with tmp.open("w", encoding="utf8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["split", *values])
        writer.writeheader()
        for split in ("Eval", "Eval_C3"):
            writer.writerow(dict(split=split, **values))
    tmp.replace(CANONICAL)
    api.emit(f"RF_MERGED trees={total} Eval={len(target)}")


def submit(jobs):
    def push(job):
        result = api.api(job["account"], "push", "-p", str(ROOT / job["folder"]),
                         retry_transport=False)
        message = result.stdout + result.stderr
        if result.returncode or "successfully pushed" not in message.lower():
            raise RuntimeError(message.strip()[-350:])
        url = re.search(r"https://www\.kaggle\.com/code/([\w-]+/[\w-]+)", message)
        return url.group(1) if url else job["slug"]

    blocked = set()
    while True:
        wave = {}
        for job in jobs:
            if job["status"] == "pending" and job["account"] not in blocked:
                wave.setdefault(job["account"], job)
        if not wave:
            return
        for job in wave.values():
            job["status"] = "submitting"
        api.manifest_save(jobs)
        with ThreadPoolExecutor(max_workers=3) as pool:
            requests = {pool.submit(push, job): job for job in wave.values()}
            for future in as_completed(requests):
                job = requests[future]
                try:
                    slug = future.result()
                    if slug.split("/", 1)[0] != job["account"]:
                        raise RuntimeError(f"Unexpected owner returned by Kaggle: {slug}")
                except RuntimeError as error:
                    job["issue"] = str(error)
                    blocked.add(job["account"])
                    api.emit(f"PUSH_UNCONFIRMED {job['slug']} {error}")
                else:
                    now = time.time()
                    job.update(slug=slug, status="submitted", pushed_at=now, check_at=now + 120)
                    api.emit(f"PUSHED {slug} trees={job['stop']-job['start']}")
                api.manifest_save(jobs)


def watch(jobs):
    submit(jobs)
    while True:
        for job in jobs:
            if job["status"] != "submitted" or job["check_at"] > time.time():
                continue
            try:
                observed = api.status(job)
            except RuntimeError as error:
                job["check_at"] = time.time() + 900
                api.manifest_save(jobs)
                api.emit(f"STATUS_DEFERRED {job['slug']} {error}")
                continue
            if observed == "COMPLETE":
                try:
                    collect(job)
                except RuntimeError as error:
                    job["check_at"] = time.time() + 900
                    api.emit(f"DOWNLOAD_DEFERRED {job['slug']} {error}")
                else:
                    job["status"] = "collected"
                    api.emit(f"COLLECTED {job['slug']}")
            elif observed == "RUNNING":
                job["check_at"] = max(time.time() + 900,
                                      job["pushed_at"] + job["predicted_runtime_sec"])
            elif observed == "QUEUED" and time.time() < job["pushed_at"] + 7200:
                job["check_at"] = job["pushed_at"] + 7200
            elif observed == "QUEUED":
                job.update(status="blocked", issue="Still queued after two hours; cancel exact session before retry")
                api.emit(f"QUEUE_BLOCKED {job['slug']}")
            else:
                job.update(status="failed", issue=observed)
                api.emit(f"FAILED {job['slug']} {observed}")
            api.manifest_save(jobs)
        future = [job["check_at"] for job in jobs if job["status"] == "submitted"]
        if not future:
            break
        wait = max(0, min(future) - time.time())
        api.emit(f"RF_SHARDS active={len(future)} next={wait:.0f}s")
        while (remaining := min(future) - time.time()) > 0:
            time.sleep(min(remaining, 60))
    if all(job["status"] == "collected" for job in jobs):
        merge(jobs)
    else:
        pending = [job["slug"] for job in jobs if job["status"] != "collected"]
        raise RuntimeError(f"RF shards incomplete: {pending}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--split-more", action="store_true")
    parser.add_argument("--repair-old-slugs", action="store_true")
    args = parser.parse_args()
    prefix = "rf-small-shards" if args.split_more else "rf-shards"
    api.STATE = ROOT / f"{prefix}-state.json"
    with (ROOT / f".{prefix}.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        jobs = initialize(ROOT / f"{prefix}.json")
        if args.repair_old_slugs:
            if args.split_more:
                parser.error("Old slug repair applies only to the initial three shards")
            for i, job in enumerate(jobs, 1):
                job["slug"] = f"kienvo134/ds317-c3-rf-f3-s999-part-{i}"
            api.manifest_save(jobs)
        if any(job["account"] == "tuankietquach" and job["status"] != "collected" for job in jobs):
            token = getpass.getpass("Kaggle token for tuankietquach: ").strip()
            default_command = api.command

            def command(account, *args):
                if account != "tuankietquach":
                    return default_command(account, *args)
                env = dict(os.environ, PYTHONIOENCODING="utf8", KAGGLE_API_TOKEN=token)
                return subprocess.run(["kaggle", "kernels", *args], env=env, text=True,
                                      encoding="utf8", errors="replace",
                                      capture_output=True, timeout=150)

            api.command = command
        watch(jobs)
