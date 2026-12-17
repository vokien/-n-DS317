"""Flexible multi-account Kaggle dispatcher for DS317 C3 Baseline 7 upgrades."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import closing
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import random
import re
import sqlite3
import subprocess
import tempfile
import time
from typing import Any


ROOT = Path(__file__).resolve().parent
WORKSPACE_ROOT = ROOT.parents[2]
ACCOUNTS_FILE = ROOT / "accounts.json"
CLIENT_ZONE = timezone(timedelta(hours=7))
ACTIVE_STATES = {"submitting", "submitted", "queued", "running"}
TERMINAL_FAIL = {"ERROR", "CANCEL_ACKNOWLEDGED", "CANCEL_REQUESTED"}


def emit(message: str) -> None:
    """Print a timestamped status line immediately."""
    now = datetime.now(CLIENT_ZONE).strftime("%H:%M:%S")
    print(f"[{now}] PID={os.getpid()} {message}", flush=True)


def load_accounts() -> list[dict[str, Any]]:
    """Load enabled Kaggle accounts and attach auth descriptors safely."""
    raw = json.loads(ACCOUNTS_FILE.read_text(encoding="utf8"))
    env_path = WORKSPACE_ROOT / ".env"
    env_lines = (
        env_path.read_text(encoding="utf-8-sig", errors="ignore").splitlines()
        if env_path.exists()
        else []
    )
    accounts: list[dict[str, Any]] = []
    for entry in raw.get("accounts", []):
        if not entry.get("enabled", True):
            continue
        owner = str(entry["owner"]).strip()
        mode = str(entry.get("auth_mode", "env")).strip().lower()
        info = dict(entry)
        info["owner"] = owner
        if mode == "env":
            cred = _find_env_credentials(owner, env_lines)
            if not cred:
                raise ValueError(f"Missing KGAT token or JSON key in .env for {owner}")
            info.update(cred)
        elif mode == "profile":
            pdir = Path.home() / ".kaggle" / "profiles" / owner
            tok_file = pdir / "access_token"
            if not tok_file.is_file():
                raise FileNotFoundError(f"Missing access_token in {pdir}")
            info["_profile_dir"] = str(pdir)
            info["_token"] = tok_file.read_text(encoding="utf8").strip()
        elif mode != "default":
            raise ValueError(f"Unsupported auth_mode '{mode}' for {owner}")
        accounts.append(info)
    if not accounts:
        raise ValueError("No enabled Kaggle accounts configured.")
    return accounts


def _find_env_credentials(owner: str, lines: list[str]) -> dict[str, str] | None:
    pattern = re.compile(rf"\b{re.escape(owner)}\b", re.IGNORECASE)
    found: list[dict[str, str]] = []
    for line in lines:
        if line.lstrip().startswith("#"):
            continue
        if not pattern.search(line):
            continue
        toks = re.findall(r"\bKGAT_[A-Za-z0-9]+\b", line)
        for tok in toks:
            found.append({"_token": tok})
        for jm in re.findall(r"\{[^{}]*\}", line):
            try:
                obj = json.loads(jm)
            except Exception:
                continue
            uname = str(obj.get("username", "")).strip()
            key = str(obj.get("key", "")).strip()
            if uname.lower() == owner.lower() and key:
                found.append({"_username": uname, "_key": key})
    if len(found) > 1:
        raise ValueError(f"Multiple credentials in .env matched {owner}")
    return found[0] if found else None


def build_env(account_cfg: dict[str, Any]) -> dict[str, str]:
    """Build subprocess environment for a Kaggle account without leaking."""
    env = dict(os.environ, PYTHONIOENCODING="utf8")
    env.pop("KAGGLE_API_TOKEN", None)
    env.pop("KAGGLE_CONFIG_DIR", None)
    env.pop("KAGGLE_USERNAME", None)
    env.pop("KAGGLE_KEY", None)
    mode = str(account_cfg.get("auth_mode", "env")).lower()
    if mode == "profile":
        env["KAGGLE_CONFIG_DIR"] = str(account_cfg["_profile_dir"])
        env["KAGGLE_API_TOKEN"] = str(account_cfg["_token"])
    elif mode == "env":
        if "_token" in account_cfg:
            env["KAGGLE_API_TOKEN"] = str(account_cfg["_token"])
        elif "_username" in account_cfg and "_key" in account_cfg:
            fake_home = (
                Path(tempfile.gettempdir())
                / f"kaggle_home_{account_cfg['owner']}"
            )
            kdir = fake_home / ".kaggle"
            kdir.mkdir(parents=True, exist_ok=True)
            kjson = kdir / "kaggle.json"
            kjson.write_text(
                json.dumps(
                    {
                        "username": str(account_cfg["_username"]),
                        "key": str(account_cfg["_key"]),
                    }
                ),
                encoding="utf8",
            )
            env["USERPROFILE"] = str(fake_home)
            env["HOME"] = str(fake_home)
            env["KAGGLE_CONFIG_DIR"] = str(kdir)
    return env


def run_kaggle(
    account_cfg: dict[str, Any],
    args: list[str],
    retry_transport: bool = True,
    timeout: int = 180,
) -> subprocess.CompletedProcess[str]:
    """Invoke Kaggle CLI with 429 and transient 5xx/timeout backoff."""
    env = build_env(account_cfg)
    owner = account_cfg["owner"]
    for attempt in range(4):
        try:
            proc = subprocess.run(
                ["kaggle", "kernels", *args],
                capture_output=True,
                text=True,
                encoding="utf8",
                errors="replace",
                env=env,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            if not retry_transport or attempt == 3:
                raise RuntimeError(f"{owner}: {args[0]} timed out") from None
            time.sleep(45 * (2**attempt))
            continue

        msg = proc.stdout + "\n" + proc.stderr
        if "429" in msg or "too many requests" in msg.lower():
            if attempt == 3:
                raise RuntimeError(f"{owner}: HTTP 429 after retries")
            hdr = re.search(r"retry-after\s*[:=]\s*(\d+)", msg, re.I)
            wait_s = max(int(hdr[1]) if hdr else 0, 90 * (2**attempt))
            wait_s += random.uniform(5, 20)
            emit(f"BACKOFF owner={owner} http=429 sleep={wait_s:.0f}s")
            time.sleep(wait_s)
            continue
        if (
            proc.returncode
            and retry_transport
            and re.search(r"\b50[0234]\b|timed out|connection", msg, re.I)
            and attempt < 3
        ):
            time.sleep(45 * (2**attempt))
            continue
        return proc
    raise AssertionError("Unreachable")


def save_state(state_path: Path, jobs: list[dict[str, Any]]) -> None:
    """Atomically persist dispatcher state JSON."""
    tmp = state_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(jobs, indent=2, ensure_ascii=False), encoding="utf8")
    tmp.replace(state_path)


def sync_kernel_owner(job: dict[str, Any], owner: str) -> None:
    """Update kernel-metadata.json slug to match assigned owner."""
    folder = ROOT / job["folder"]
    meta_path = folder / "kernel-metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf8"))
    kernel_name = meta["id"].split("/", 1)[1]
    new_slug = f"{owner}/{kernel_name}"
    if meta["id"] != new_slug:
        meta["id"] = new_slug
        meta_path.write_text(
            json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf8"
        )
    job["account"] = owner
    job["slug"] = new_slug


def slot_usage(jobs: list[dict[str, Any]]) -> dict[tuple[str, str], int]:
    """Count active jobs per (account, device)."""
    counts: dict[tuple[str, str], int] = {}
    for job in jobs:
        if job.get("status") in ACTIVE_STATES:
            key = (str(job["account"]), str(job["device"]))
            counts[key] = counts.get(key, 0) + 1
    return counts


def has_free_slot(
    jobs: list[dict[str, Any]],
    accounts: dict[str, dict[str, Any]],
    blocked_until: dict[tuple[str, str], float],
) -> bool:
    """Return True if at least one pending job can immediately claim a slot."""
    usage = slot_usage(jobs)
    now = time.time()
    for job in jobs:
        if job.get("status") != "pending":
            continue
        dev = str(job["device"])
        slot_field = "gpu_slots" if dev == "gpu" else "cpu_slots"
        for ow, cfg in accounts.items():
            if (
                int(cfg.get(slot_field, 0)) > 0
                and blocked_until.get((ow, dev), 0.0) <= now
                and usage.get((ow, dev), 0) < int(cfg.get(slot_field, 0))
            ):
                return True
    return False


def assign_pending_slots(
    jobs: list[dict[str, Any]],
    accounts: dict[str, dict[str, Any]],
    blocked_until: dict[tuple[str, str], float],
) -> list[dict[str, Any]]:
    """Select pending jobs matching free CPU or GPU slots."""
    usage = slot_usage(jobs)
    now = time.time()
    wave: list[dict[str, Any]] = []

    for job in jobs:
        if job.get("status") != "pending":
            continue
        dev = str(job["device"])
        slot_field = "gpu_slots" if dev == "gpu" else "cpu_slots"
        # Prefer pre-assigned owner if eligible and free, else pick least loaded.
        candidates = [
            ow for ow, cfg in accounts.items()
            if int(cfg.get(slot_field, 0)) > 0
            and blocked_until.get((ow, dev), 0.0) <= now
            and usage.get((ow, dev), 0) < int(cfg.get(slot_field, 0))
        ]
        if not candidates:
            continue
        pref = job.get("account")
        if pref in candidates:
            chosen = str(pref)
        else:
            chosen = min(
                candidates,
                key=lambda o: (usage.get((o, dev), 0), int(accounts[o][slot_field]) * -1),
            )
        sync_kernel_owner(job, chosen)
        usage[(chosen, dev)] = usage.get((chosen, dev), 0) + 1
        wave.append(job)
        if len(wave) >= 8:
            break
    return wave


def push_job(
    job: dict[str, Any], account_cfg: dict[str, Any]
) -> tuple[str, int | None, str]:
    """Push a single notebook folder to Kaggle."""
    proc = run_kaggle(
        account_cfg,
        ["push", "-p", str(ROOT / job["folder"])],
        retry_transport=False,
    )
    info = (proc.stdout + "\n" + proc.stderr).strip()
    if proc.returncode == 0 and "successfully pushed" in info.lower():
        ver_m = re.search(r"Kernel version (\d+)", info, re.I)
        url_m = re.search(r"https://www\.kaggle\.com/code/([\w-]+/[\w-]+)", info)
        ver = int(ver_m[1]) if ver_m else None
        slug = url_m[1] if url_m else job["slug"]
        return "submitted", ver, slug
    if re.search(r"maximum.*session|quota|concurren", info, re.I):
        return "cap", None, info[-400:]
    return "error", None, info[-400:]


def job_ref(job: dict[str, Any]) -> str:
    """Return versioned Kaggle kernel reference when known."""
    ver = job.get("version")
    return f"{job['slug']}/{ver}" if ver else str(job["slug"])


def check_status(job: dict[str, Any], account_cfg: dict[str, Any]) -> str:
    """Query Kaggle worker status."""
    proc = run_kaggle(account_cfg, ["status", job_ref(job)], timeout=60)
    out = proc.stdout + "\n" + proc.stderr
    match = re.search(r"KernelWorkerStatus\.(\w+)", out, re.I)
    if proc.returncode == 0 and match:
        return match[1].upper()
    return f"UNKNOWN: {out.strip()[-180:]}"


def validate_sqlite(db_path: Path) -> tuple[bool, dict[str, int]]:
    """Run PRAGMA integrity_check and count trial states."""
    if not db_path.is_file():
        return False, {}
    with closing(sqlite3.connect(str(db_path))) as conn:
        integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
        rows = conn.execute(
            "SELECT state, COUNT(*) FROM trials GROUP BY state"
        ).fetchall()
    counts = {str(st): int(cnt) for st, cnt in rows}
    return integrity == "ok", counts


def collect_outputs(
    job: dict[str, Any], account_cfg: dict[str, Any], stage: str
) -> dict[str, Any]:
    """Download outputs by exact version and validate required artifacts."""
    del stage
    dest = ROOT / "results" / job["folder"]
    dest.mkdir(parents=True, exist_ok=True)
    proc = run_kaggle(
        account_cfg,
        ["output", job_ref(job), "-o", "-p", str(dest)],
        timeout=240,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"Output download failed for {job_ref(job)}: {proc.stderr[-300:]}"
        )
    kind = str(job.get("kind", "eval"))
    if kind == "tpe":
        db_ok, counts = validate_sqlite(dest / "optuna_checkpoint.sqlite3")
        req_ok = db_ok and (dest / "trials.json").is_file()
        if not req_ok:
            raise RuntimeError(
                f"Invalid TPE artifacts in {dest}: db_ok={db_ok}"
            )
        return {"sqlite_ok": db_ok, "trial_counts": counts}
    if not (dest / "metrics.csv").is_file():
        raise RuntimeError(f"Missing metrics.csv in {dest}")
    return {"metrics_csv": True}


def maybe_spawn_stage2_eval(jobs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Idempotently append Stage 2B Eval jobs for any fold whose TPE hit 30/30."""
    import build_stage2

    existing = {str(j["folder"]) for j in jobs}
    by_folder = {str(j["folder"]): j for j in jobs}
    added: list[dict[str, Any]] = []

    def _is_complete_30(folder: str) -> bool:
        job = by_folder.get(folder)
        if not job or job.get("status") != "collected":
            return False
        bp = ROOT / "results" / folder / "best_params.json"
        if not bp.is_file():
            return False
        data = json.loads(bp.read_text(encoding="utf8"))
        return int(data.get("completed_trials", 0)) == 30

    for fold in (3, 2, 1):
        for model_name, short_tag in (("LightGBM", "lgb"), ("CatBoost", "cat")):
            tpe_folder = f"stage2_tpe/{short_tag}-tpe-f{fold}"
            sentinel = f"stage2_eval/{short_tag}-tpe-eval-f{fold}-s42"
            if sentinel not in existing and _is_complete_30(tpe_folder):
                new_jobs = build_stage2.build_gbdt_eval_for_fold(
                    model_name, short_tag, fold
                )
                added.extend(new_jobs)
                existing.update(str(j["folder"]) for j in new_jobs)
                emit(f"AUTO_SPAWN_EVAL {model_name} Fold_{fold} (+{len(new_jobs)} CPU)")

        dl_folders = [
            f"stage2_tpe/{tag}-tpe-f{fold}"
            for tag in ("bilstm", "patchtst", "tft", "stgnn")
        ]
        dl_sentinel = f"stage2_eval/dl4-tpe-eval-f{fold}-s42"
        if dl_sentinel not in existing and all(_is_complete_30(f) for f in dl_folders):
            new_jobs = build_stage2.build_dl4_eval_for_fold(fold)
            added.extend(new_jobs)
            existing.update(str(j["folder"]) for j in new_jobs)
            emit(f"AUTO_SPAWN_EVAL DL4 Fold_{fold} (+{len(new_jobs)} GPU)")

    if added:
        jobs.extend(added)
    return added


def run_stage(
    stage: str, queue_path: Path, state_path: Path, auto_eval: bool = False
) -> None:
    """Dispatch and monitor all jobs for the given stage until done."""
    if state_path.is_file():
        jobs = json.loads(state_path.read_text(encoding="utf8"))
    else:
        jobs = json.loads(queue_path.read_text(encoding="utf8"))
        save_state(state_path, jobs)

    if auto_eval and maybe_spawn_stage2_eval(jobs):
        save_state(state_path, jobs)

    blocked_until: dict[tuple[str, str], float] = {}
    emit(f"DISPATCH START stage={stage} jobs={len(jobs)} auto_eval={auto_eval}")

    while True:
        accounts = {a["owner"]: a for a in load_accounts()}
        wave = assign_pending_slots(jobs, accounts, blocked_until)
        if wave:
            for job in wave:
                job["status"] = "submitting"
            save_state(state_path, jobs)
            with ThreadPoolExecutor(max_workers=4) as pool:
                futs = {
                    pool.submit(push_job, job, accounts[job["account"]]): job
                    for job in wave
                }
                for fut in as_completed(futs):
                    job = futs[fut]
                    dev = str(job["device"])
                    owner = str(job["account"])
                    try:
                        st, ver, msg = fut.result()
                    except Exception as exc:
                        st, ver, msg = "error", None, str(exc)
                    now = time.time()
                    if st == "submitted":
                        job.update(
                            status="submitted",
                            version=ver,
                            slug=msg,
                            pushed_at=now,
                            check_at=now + 120,
                            issue=None,
                        )
                        emit(f"PUSHED {job_ref(job)} ({dev})")
                    elif st == "cap":
                        job.update(status="pending", issue=msg)
                        blocked_until[(owner, dev)] = now + 300
                        emit(f"CAPACITY owner={owner} dev={dev} retry_in=300s")
                    else:
                        job.update(status="pending", issue=msg)
                        blocked_until[(owner, dev)] = now + 180
                        emit(f"PUSH_RETRY {job['slug']} err={msg[:160]}")
                    save_state(state_path, jobs)

        now = time.time()
        to_check = [
            j for j in jobs
            if j.get("status") in ACTIVE_STATES and (j.get("check_at") or 0) <= now
        ]
        for job in to_check:
            cfg = accounts[job["account"]]
            worker = check_status(job, cfg)
            job["last_api_check"] = time.time()
            if worker == "COMPLETE":
                try:
                    info = collect_outputs(job, cfg, stage)
                    job.update(status="collected", artifact_info=info, issue=None)
                    emit(f"COLLECTED {job_ref(job)} {info}")
                except Exception as exc:
                    job.update(status="failed", issue=str(exc)[-300:])
                    emit(f"COLLECT_FAIL {job_ref(job)} {exc}")
            elif worker in TERMINAL_FAIL:
                if job.get("kind") == "tpe":
                    try:
                        info = collect_outputs(job, cfg, stage)
                        job.update(
                            status="partial_tpe",
                            worker_status=worker,
                            artifact_info=info,
                        )
                        emit(f"PARTIAL_TPE {job_ref(job)} ({worker}) {info}")
                    except Exception as exc:
                        job.update(
                            status="failed",
                            worker_status=worker,
                            issue=str(exc)[-300:],
                        )
                        emit(f"FAILED {job_ref(job)} ({worker}) {exc}")
                else:
                    job.update(status="failed", worker_status=worker)
                    emit(f"FAILED {job_ref(job)} status={worker}")
            elif worker == "QUEUED":
                queued_sec = time.time() - float(job.get("pushed_at") or time.time())
                job.update(status="queued", check_at=time.time() + 120)
                if job["device"] == "gpu" and queued_sec > 120:
                    emit(
                        f"WARN_GPU_QUEUED {job_ref(job)} queued={queued_sec:.0f}s"
                    )
            elif worker == "RUNNING":
                job.update(status="running", check_at=time.time() + 240)
            else:
                job["check_at"] = time.time() + 120
            save_state(state_path, jobs)

        if auto_eval and to_check and maybe_spawn_stage2_eval(jobs):
            save_state(state_path, jobs)

        done_states = {"collected", "failed", "partial_tpe"}
        remaining = [j for j in jobs if j.get("status") not in done_states]
        if not remaining:
            summary = {}
            for j in jobs:
                summary[j["status"]] = summary.get(j["status"], 0) + 1
            emit(f"DISPATCH DONE stage={stage} summary={summary}")
            break

        # Also log heartbeat periodically
        counts_st: dict[str, int] = {}
        for j in jobs:
            counts_st[j["status"]] = counts_st.get(j["status"], 0) + 1
        emit(f"HEARTBEAT stage={stage} states={counts_st}")
        time.sleep(5 if has_free_slot(jobs, accounts, blocked_until) else 60)


def main() -> None:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", required=True)
    parser.add_argument("--queue", default=None)
    parser.add_argument("--state", default=None)
    parser.add_argument("--auto-eval", action="store_true")
    args = parser.parse_args()
    q_path = Path(args.queue) if args.queue else ROOT / f"queue_{args.stage}.json"
    s_path = (
        Path(args.state)
        if args.state
        else ROOT / f"dispatch_state_{args.stage}.json"
    )
    run_stage(args.stage, q_path, s_path, auto_eval=args.auto_eval)


if __name__ == "__main__":
    main()
