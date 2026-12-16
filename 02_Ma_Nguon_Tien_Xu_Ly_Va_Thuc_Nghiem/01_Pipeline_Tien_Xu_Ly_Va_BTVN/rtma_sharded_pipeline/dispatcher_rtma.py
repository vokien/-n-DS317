"""Dispatch 15 RTMA shards across multi-account Kaggle CPU workers (no auto-agg)."""

from __future__ import annotations

import json
import msvcrt
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
DOT24_ROOT = ROOT.parents[1] / "24_C3_Baseline7_Upgrades"
sys.path.insert(0, str(DOT24_ROOT))

import dispatcher as shared_disp  # noqa: E402

QUEUE_FILE = ROOT / "queue_rtma.json"
STATE_FILE = ROOT / "dispatch_state_rtma.json"
TZ = timezone(timedelta(hours=7))
POLL_INTERVAL_SEC = 45
COOLDOWN_SEC = 4


def emit(msg: str) -> None:
    """Print timestamped message immediately."""
    now = datetime.now(TZ).strftime("%H:%M:%S")
    print(f"[{now}] {msg}", flush=True)


def cleanup_temp_kaggle_homes() -> None:
    """Remove temporary isolated Kaggle HOME folders."""
    for item in Path(tempfile.gettempdir()).glob("kaggle_home_*"):
        if item.is_dir():
            shutil.rmtree(item, ignore_errors=True)


def run_kaggle_acc(
    account_cfg: dict[str, Any], args: list[str], timeout: int = 120
) -> subprocess.CompletedProcess:
    """Invoke Kaggle CLI under isolated account environment."""
    return shared_disp.run_kaggle(account_cfg, args, timeout=timeout)


def push_shard(
    job: dict[str, Any], account_cfg: dict[str, Any]
) -> tuple[bool, str | None, str]:
    """Push one shard folder cleanly."""
    proc = run_kaggle_acc(
        account_cfg, ["push", "-p", str(ROOT / job["folder"])], timeout=120
    )
    out = (proc.stdout + "\n" + proc.stderr).strip()
    ok = proc.returncode == 0 and "successfully pushed" in out.lower()
    m = re.search(r"https://www\.kaggle\.com/code/([\w-]+/[\w-]+)", out)
    live_slug = m.group(1) if m else None
    return ok, live_slug, out[-300:]


def query_shard_status(
    job: dict[str, Any], account_cfg: dict[str, Any]
) -> str:
    """Query status of one shard kernel."""
    proc = run_kaggle_acc(account_cfg, ["status", job["slug"]], timeout=60)
    out = proc.stdout + "\n" + proc.stderr
    m = re.search(r"KernelWorkerStatus\.(\w+)", out, re.I)
    if proc.returncode == 0 and m:
        return m.group(1).upper()
    return f"UNKNOWN:{out.strip()[-120:]}"


def update_shard_owner(job: dict[str, Any], new_owner: str) -> None:
    """Reassign a pending shard folder and slug to another Kaggle account."""
    meta_path = ROOT / job["folder"] / "kernel-metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    tail = job["slug"].split("/", 1)[1]
    new_slug = f"{new_owner}/{tail}"
    meta["id"] = new_slug
    meta_path.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    job["account"] = new_owner
    job["slug"] = new_slug


def sync_aggregator_metadata(queue: list[dict[str, Any]]) -> None:
    """Keep aggregator kernel_sources synced with actual shard slugs."""
    agg_meta_path = ROOT / "aggregator" / "kernel-metadata.json"
    if not agg_meta_path.is_file():
        return
    meta = json.loads(agg_meta_path.read_text(encoding="utf-8"))
    expected = [j["slug"] for j in queue]
    if meta.get("kernel_sources") != expected:
        meta["kernel_sources"] = expected
        agg_meta_path.write_text(
            json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
        )


def save_state(queue: list[dict[str, Any]]) -> None:
    """Persist dispatch_state_rtma.json atomically."""
    sync_aggregator_metadata(queue)
    tmp = STATE_FILE.with_suffix(".json.tmp")
    tmp.write_text(
        json.dumps(
            {
                "shards": queue,
                "aggregator": {
                    "status": "manual_run_only",
                    "notebook": str(ROOT / "aggregator/experiment.ipynb"),
                    "target_slug": "kienvo134/t-i-d-li-u-th-i-ti-t",
                },
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    tmp.replace(STATE_FILE)


def main() -> None:
    """Push all pending shards across accounts and monitor until completion."""
    shared_disp.ROOT = ROOT
    shared_disp.ACCOUNTS_FILE = DOT24_ROOT / "accounts.json"
    accounts = {a["owner"]: a for a in shared_disp.load_accounts()}

    lock_path = ROOT / ".dispatcher_rtma.lock"
    with lock_path.open("a+b") as lock_file:
        lock_file.seek(0)
        try:
            msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as exc:
            raise RuntimeError("dispatcher_rtma.py already running") from exc

        try:
            if STATE_FILE.is_file():
                state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
                queue = state["shards"]
            else:
                queue = json.loads(QUEUE_FILE.read_text(encoding="utf-8"))

            emit(f"RTMA MULTI-ACCOUNT SHARD DISPATCH START total={len(queue)}")
            avoid_owners: set[str] = {"kien1344"}
            while True:
                active = [
                    j
                    for j in queue
                    if j["status"] in ("submitted", "queued", "running")
                ]
                for job in active:
                    acc_cfg = accounts[job["account"]]
                    st = query_shard_status(job, acc_cfg)
                    if st == "COMPLETE":
                        job["status"] = "complete"
                        emit(f"COMPLETE {job['slug']}")
                    elif st in (
                        "ERROR",
                        "CANCEL_ACKNOWLEDGED",
                        "CANCEL_REQUESTED",
                    ):
                        retries = int(job.get("retries", 0))
                        if retries < 3:
                            avoid_owners.add(job["account"])
                            job["retries"] = retries + 1
                            job["status"] = "pending"
                            emit(
                                f"FAILED_RETRY [{job['account']}] {job['slug']} "
                                f"-> {st} (retry {job['retries']}/3)"
                            )
                        else:
                            job["status"] = f"failed:{st}"
                            emit(f"FAILED {job['slug']} -> {st}")
                    elif st in ("QUEUED", "RUNNING"):
                        job["status"] = st.lower()

                pending = [j for j in queue if j["status"] == "pending"]
                for job in pending:
                    def active_count(owner: str) -> int:
                        return sum(
                            1
                            for x in queue
                            if x["account"] == owner
                            and x["status"] in ("submitted", "queued", "running")
                        )

                    other_owners = sorted(
                        [
                            o
                            for o in accounts
                            if o != job["account"] and o not in avoid_owners
                        ],
                        key=active_count,
                    )
                    candidates = (
                        other_owners
                        if (
                            job["account"] == "kienvo134"
                            or job["account"] in avoid_owners
                            or int(job.get("retries", 0)) > 0
                        )
                        else [job["account"]] + other_owners
                    )
                    for owner in candidates:
                        acc_cfg = accounts[owner]
                        if active_count(owner) >= int(
                            acc_cfg.get("cpu_slots", 5)
                        ):
                            continue
                        if owner != job["account"]:
                            old_acc = job["account"]
                            update_shard_owner(job, owner)
                            emit(f"REASSIGN [{old_acc}->{owner}] {job['slug']}")
                        ok, live_slug, info = push_shard(job, acc_cfg)
                        if ok:
                            if live_slug:
                                job["slug"] = live_slug
                            job["status"] = "submitted"
                            emit(f"PUSHED [{job['account']}] {job['slug']}")
                            time.sleep(COOLDOWN_SEC)
                            break
                        emit(
                            f"PUSH_DEFER [{job['account']}] {job['slug']} -> {info}"
                        )
                        if "Maximum batch CPU session" not in info:
                            break

                counts: dict[str, int] = {}
                for j in queue:
                    counts[j["status"]] = counts.get(j["status"], 0) + 1
                save_state(queue)
                emit(f"HEARTBEAT shards={counts}")

                remaining = sum(
                    1
                    for j in queue
                    if j["status"] in ("pending", "submitted", "queued", "running")
                )
                if remaining == 0:
                    emit("ALL 15 RTMA SHARDS FINISHED! Aggregator left for manual run.")
                    break
                time.sleep(POLL_INTERVAL_SEC)
        finally:
            cleanup_temp_kaggle_homes()
            lock_file.seek(0)
            msvcrt.locking(lock_file.fileno(), msvcrt.LK_UNLCK, 1)


if __name__ == "__main__":
    main()
