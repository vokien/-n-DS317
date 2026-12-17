"""Dispatch private CPU notebooks and assemble the paired RF experiment."""
import argparse
import csv
import json
import math
import msvcrt
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from statistics import mean

import numpy as np
from build import ACCOUNTS, SLOTS

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent / "14_C3_Four_Horizons"
sys.path.insert(0, str(BASE))
import watch_kaggle as api

api.ROOT = ROOT
api.STATE = ROOT / "dispatch_state.json"
original_command = api.command
ACTIVE = {"submitting", "submitted", "running", "queued"}
SCORES = ("mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae")


def credentials(accounts):
    required = set(accounts) - set(ACCOUNTS[:2])
    if not required:
        return {}
    owners = "|".join(re.escape(a) for a in sorted(required))
    parsed = {}
    for line in (ROOT.parents[2] / ".env").read_text(encoding="utf-8-sig").splitlines():
        if line.lstrip().startswith("#"):
            continue
        names = re.findall(rf"\b({owners})\b", line, re.I)
        matches = re.findall(r"\bKGAT_[A-Za-z0-9]+\b", line)
        if len(names) == len(matches) == 1:
            owner = names[0].lower()
            if owner in parsed:
                raise ValueError(f"Multiple Kaggle credentials for {owner}")
            parsed[owner] = matches[0]
    missing = required - parsed.keys()
    if missing:
        raise ValueError("Missing account entries in .env: " + ", ".join(sorted(missing)))
    return parsed


def command_for(tokens):
    def call(owner, *args):
        if owner in ACCOUNTS[:2]:
            return original_command(owner, *args)
        env = dict(os.environ, PYTHONIOENCODING="utf8", KAGGLE_API_TOKEN=tokens[owner])
        return subprocess.run(["kaggle", "kernels", *args], env=env, capture_output=True,
                              text=True, encoding="utf8", errors="replace", timeout=150)
    return call


def push(job):
    result = api.api(job["account"], "push", "-p", str(ROOT / job["folder"]),
                     retry_transport=False)
    info = result.stdout + result.stderr
    if not result.returncode and "successfully pushed" in info.lower():
        match = re.search(r"Kernel version (\d+)", info, re.I)
        url = re.search(r"https://www\.kaggle\.com/code/([\w-]+/[\w-]+)", info)
        return "submitted", int(match[1]) if match else None, url[1] if url else job["slug"]
    mode = "cap" if re.search(r"maximum.*session|quota|concurren", info, re.I) else "submitting"
    return mode, None, info.strip()[-450:]


def fill(jobs, blocked):
    wave = []
    for owner in ACCOUNTS:
        if blocked.get(owner, 0) > time.time():
            continue
        used = sum(j["account"] == owner and j["status"] in ACTIVE for j in jobs)
        if used >= SLOTS[owner]:
            continue
        candidate = next((j for j in jobs if j["account"] == owner and j["status"] == "pending"), None)
        if candidate:
            wave.append(candidate)
    if not wave:
        return False
    for job in wave:
        job.update(status="submitting", check_at=time.time()+120, pushed_at=time.time())
    api.manifest_save(jobs)
    with ThreadPoolExecutor(max_workers=3) as threads:
        requests = {threads.submit(push, job): job for job in wave}
        for future in as_completed(requests):
            job = requests[future]
            try:
                state, version, message = future.result()
            except (RuntimeError, subprocess.TimeoutExpired) as error:
                state, version, message = "submitting", None, str(error)
            if state == "submitted":
                now = time.time()
                job.update(status=state, version=version, slug=message, check_at=now+120, pushed_at=now)
                api.emit(f"PUSHED {job['slug']}")
            elif state == "cap":
                job.update(status="pending", issue=message)
                blocked[job["account"]] = time.time()+900
                api.emit(f"CAPACITY {job['slug']} {message}")
            else:
                job["issue"] = message
                blocked[job["account"]] = time.time()+900
                api.emit(f"PUSH_UNCONFIRMED {job['slug']} {message}")
            api.manifest_save(jobs)
    return True


def ref(job):
    return f"{job['slug']}/{job['version']}" if job.get("version") else job["slug"]


def status(job):
    result = api.api(job["account"], "status", ref(job))
    match = re.search(r"KernelWorkerStatus\.(\w+)", result.stdout, re.I)
    return match[1].upper() if not result.returncode and match else "UNKNOWN"


def collect(job):
    dest = ROOT / "results" / job["folder"]
    required = {"rf_refine.npz"} if job["kind"] == "rf" else {"metrics.csv"}
    if job["kind"] == "checkpoints":
        required.add("blend_inputs.npz")
    if not all((dest / name).is_file() for name in required):
        expression = "^(" + "|".join(re.escape(n) for n in sorted(required)) + ")$"
        api.api(job["account"], "output", ref(job), "-p", str(dest),
                "--file-pattern", expression)
    if not all((dest / n).is_file() for n in required):
        raise RuntimeError(f"Missing artifact for {job['slug']}")


def masks(y):
    return [(y >= 0) & (y <= 24), (y > 24) & (y <= 48),
            (y > 48) & (y <= 72), (y > 72) & (y <= 168)]


def merge_rf(jobs):
    for fold in range(1, 4):
        for seed in (42, 100, 999):
            group = [j for j in jobs if j["fold"] == fold and j["seed"] == seed
                     and j["kind"] in {"rf", "checkpoints"}]
            if not group or not all(j["status"] == "collected" for j in group):
                continue
            dest = ROOT / "results" / f"rf-blend-f{fold}-s{seed}.csv"
            if dest.is_file():
                continue
            control, = (j for j in group if j["kind"] == "checkpoints")
            with np.load(ROOT / "results" / control["folder"] / "blend_inputs.npz", allow_pickle=False) as data:
                cal, ev, yc, ye = [data[k] for k in ("cal", "eval", "y_cal", "y_eval")]
                hashes = tuple(data[k].item() for k in ("cal_hash", "eval_hash"))
            aggregate = [np.zeros_like(v, dtype=np.float64) for v in (cal, ev)]
            count = 0
            for job in sorted((j for j in group if j["kind"] == "rf"), key=lambda j:j["start"]):
                with np.load(ROOT / "results" / job["folder"] / "rf_refine.npz", allow_pickle=False) as data:
                    if (data["cal_hash"].item(), data["eval_hash"].item()) != hashes:
                        raise ValueError(f"RF/XGBoost row alignment mismatch Fold {fold} seed {seed}")
                    lo, hi = int(data["tree_start"]), int(data["tree_stop"])
                    assert lo == count and (lo, hi) == (job["start"], job["stop"])
                    for out, key in zip(aggregate, ("cal", "eval")):
                        out += data[key] * (hi - lo)
                    count = hi
            assert count == 350
            rc, re = [np.maximum(0, np.expm1(np.clip(out / count, -20, 10))).astype(np.float32)
                      for out in aggregate]
            w = np.zeros(len(yc))
            for band in masks(yc):
                w[band] = 1 / (4 * band.sum())
            groups_c = np.digitize(cal, [24, 48, 72, 168], right=True)
            groups_e = np.digitize(ev, [24, 48, 72, 168], right=True)
            # Restrict RF to a supporting role, learned against equally weighted bands.
            grid = np.linspace(0, 0.5, 11)

            def choose(mask):
                x,y,z,weight = cal[mask],yc[mask],rc[mask],w[mask]
                return grid[int(np.argmin([np.dot(weight,np.abs(x+a*(z-x)-y)) for a in grid]))]

            scoped = w > 0
            global_a = choose(scoped)
            weights = np.array([choose(scoped & (groups_c==i))
                if (scoped & (groups_c==i)).sum()>=100 else global_a for i in range(5)])
            rows = []
            for name, p in (("rf_blend_fixed", ev+.25*(re-ev)),
                            ("rf_blend_by_pred", ev+weights[groups_e]*(re-ev))):
                error = np.abs(ye-p)
                scores = [error[band].mean() for band in masks(ye)]
                scores.append(error[(ye>=0)&(ye<=168)].mean())
                rows.append(dict(candidate=name,fold=f"Fold_{fold}",seed=seed,**dict(zip(SCORES,scores))))
            temp = dest.with_suffix(".tmp")
            with temp.open("w", encoding="utf8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            temp.replace(dest)


def write_report(jobs):
    scores = {}
    paths = list((ROOT / "results").glob("*/metrics.csv")) + list((ROOT / "results").glob("rf-blend-*.csv"))
    for path in paths:
        with path.open(encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                if row.get("split", "Eval") == "Eval":
                    key = row["fold"], row["candidate"]
                    seeds = scores.setdefault(key, {})
                    seed = int(row["seed"])
                    if seed in seeds:
                        raise ValueError(f"Duplicate scores: {key} {seed}")
                    seeds[seed] = [float(row[column]) for column in SCORES]
    labels = ("checkpoints_two_checkpoint", "three_checkpoint", "short_checkpoint",
              "waiting_two_checkpoint", "rf_blend_fixed", "rf_blend_by_pred")
    lines = ["# MAE thực nghiệm nâng cấp C3", "",
             "MAE theo giờ trên toàn bộ dòng Eval trong từng khoảng ETA thực tế, tính riêng theo seed rồi lấy trung bình đều qua 42, 100, 999. Gộp ≤168h tính trực tiếp trên tất cả dòng thuộc [0,168] giờ."]
    for fold in (1, 2, 3):
        lines += ["", f"## Fold {fold}", "",
                  "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |",
                  "|---|---:|---:|---:|---:|---:|"]
        for name in labels:
            rows = scores.get((f"Fold_{fold}", name), {})
            missing = {42,100,999} - rows.keys()
            if missing:
                name += " · thiếu seed " + ", ".join(map(str, sorted(missing)))
                values = ["Chưa đủ"] * 5
            else:
                values = [f"{mean(col):.3f}".replace(".", ",") for col in zip(*rows.values())]
            lines.append("| " + " | ".join([name,*values]) + " |")
    dest = ROOT / "results" / "tong_hop_mae.md"
    dest.parent.mkdir(exist_ok=True)
    stage = dest.with_suffix(".tmp")
    stage.write_text("\n".join(lines)+"\n",encoding="utf8")
    stage.replace(dest)


def rebalance_pending(jobs, extra):
    owners = (*ACCOUNTS[:2], *extra)
    load = {owner: sum(j["predicted_runtime_sec"] for j in jobs
                      if j["account"] == owner and j["status"] in ACTIVE) for owner in owners}
    pending = [j for j in jobs if j["status"] == "pending" and j.get("pushed_at") is None]
    for job in sorted(pending, key=lambda j: -j["predicted_runtime_sec"]):
        owner = min(owners, key=lambda account: load[account] / SLOTS[account])
        load[owner] += job["predicted_runtime_sec"]
        slug = f"{owner}/{job['slug'].split('/', 1)[1]}"
        path = ROOT / job["folder"] / "kernel-metadata.json"
        metadata = json.loads(path.read_text(encoding="utf8"))
        metadata["id"] = slug
        stage = path.with_suffix(".tmp")
        stage.write_text(json.dumps(metadata, indent=2), encoding="utf8")
        stage.replace(path)
        job.update(account=owner, slug=slug)
    api.manifest_save(jobs)


def watch(jobs):
    blocked = {}
    while True:
        ready = [j for j in jobs if j["status"] in ACTIVE and j["check_at"] <= time.time()]
        with ThreadPoolExecutor(max_workers=3) as threads:
            calls = {threads.submit(status,j):j for j in ready}
            for future in as_completed(calls):
                job = calls[future]
                now = time.time()
                try:
                    observed = future.result()
                except (RuntimeError, subprocess.TimeoutExpired) as error:
                    observed = "UNKNOWN"
                    job["issue"] = str(error)
                job["last_api_check"] = now
                if observed == "COMPLETE":
                    job["status"] = "complete"
                elif observed == "RUNNING":
                    job.update(status="running",check_at=max(now+900,job["pushed_at"]+job["predicted_runtime_sec"]))
                elif observed == "QUEUED" and (now-job["pushed_at"] < 7200):
                    job.update(status="queued",check_at=job["pushed_at"]+7200)
                elif observed == "QUEUED":
                    job.update(status="blocked",issue="Queued >2h; verify cancellation before resubmitting")
                    blocked[job["account"]] = float("inf")
                    api.emit(f"QUEUE_BLOCKED {job['slug']}")
                elif observed in {"ERROR", "CANCEL_ACKNOWLEDGED", "CANCELLED", "CANCELED"}:
                    job.update(status="failed",issue=observed)
                else:
                    job["check_at"] = now+900
                api.manifest_save(jobs)
        sent = fill(jobs,blocked)
        updates = False
        for job in jobs:
            if job["status"] != "complete" or job.get("download_at",0)>time.time():
                continue
            try:
                collect(job)
            except (RuntimeError, subprocess.TimeoutExpired) as error:
                job.update(download_at=time.time()+900, issue=str(error))
            else:
                job["status"] = "collected"
                updates = True
                api.emit(f"COLLECTED {job['slug']}")
            api.manifest_save(jobs)
        if updates:
            merge_rf(jobs)
            write_report(jobs)
        if sent:
            continue
        dates = [j["check_at"] for j in jobs if j["status"] in ACTIVE]
        dates.extend(j.get("download_at",time.time()) for j in jobs if j["status"]=="complete")
        dates.extend(t for t in blocked.values() if math.isfinite(t) and t>time.time())
        if not dates:
            merge_rf(jobs)
            write_report(jobs)
            api.emit(f"FINISHED collected={sum(j['status']=='collected' for j in jobs)}/{len(jobs)}")
            return
        wait=max(0,min(dates)-time.time())
        api.emit(f"WAIT accepted={sum(j['status'] in ACTIVE for j in jobs)} pending={sum(j['status']=='pending' for j in jobs)} next={wait:.0f}s")
        time.sleep(min(wait,60))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--add-accounts", nargs="+", choices=ACCOUNTS[2:], default=[])
    args = parser.parse_args()
    with (ROOT / ".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        path = api.STATE if api.STATE.is_file() else ROOT / "queue.json"
        jobs = json.loads(path.read_text(encoding="utf8"))
        if args.add_accounts:
            rebalance_pending(jobs, tuple(dict.fromkeys(args.add_accounts)))
        api.command = command_for(credentials({j["account"] for j in jobs}))
        api.manifest_save(jobs)
        write_report(jobs)
        watch(jobs)
