"""Submit C3 model jobs and monitor queue, execution and artifact collection."""
import argparse
import csv
import getpass
import json
import msvcrt
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from build_notebooks import CPU, GPU

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "14_C3_Four_Horizons"))
import watch_kaggle as api

api.ROOT = ROOT
api.STATE = ROOT / "dispatch_state.json"
default_command = api.command
TEMP_ACCOUNTS = ("locdovan", "locdovan211", "tuankietquach", "liem2006")
QUEUE_SECONDS = 120
QUEUE_TIMEOUT = 2 * 3600
RECHECK = 900
MAX_RETRIES = 2
ACTIVE = {"submitting", "submitted", "running", "queued", "cancel_requested", "cancel_needs_id"}
CAPACITY = {**{(owner, "cpu"): count for owner, count in CPU.items()},
            **{(owner, "gpu"): 1 for owner in GPU}}


def eligible(job):
    if job["status"] != "pending":
        return False
    already_sent = job.get("accepted_once") or job.get("version") or job.get("retries", 0)
    return not already_sent or job.get("allow_queue_retry", False)


def move_to_cpu(job):
    path = ROOT / job["folder"] / "kernel-metadata.json"
    metadata = json.loads(path.read_text(encoding="utf8"))
    notebook_path = path.parent / metadata["code_file"]
    notebook = json.loads(notebook_path.read_text(encoding="utf8"))
    config = notebook["cells"][1]["source"]
    old = "BENCH_DEVICE = 'gpu'\n"
    if old in config:
        config[config.index(old)] = "BENCH_DEVICE = 'cpu'\n"
    elif "BENCH_DEVICE = 'cpu'\n" not in config:
        raise ValueError(f"Unexpected device configuration: {notebook_path}")
    compile("".join(config), str(notebook_path), "exec")
    stage = notebook_path.with_suffix(".tmp")
    stage.write_text(json.dumps(notebook, ensure_ascii=False), encoding="utf8")
    stage.replace(notebook_path)
    metadata["enable_gpu"] = False
    stage = path.with_suffix(".tmp")
    stage.write_text(json.dumps(metadata, indent=2), encoding="utf8")
    stage.replace(path)
    job["device"] = "cpu"
    api.emit(f"CPU_ASSIGNED {job['slug']}")


def send_command(tokens):
    def command(account, *args):
        if args[:2] == ("push", "-p"):
            metadata = json.loads((Path(args[2]) / "kernel-metadata.json").read_text(encoding="utf8"))
            if metadata["enable_gpu"]:
                if account not in GPU:
                    raise ValueError(f"GPU is disallowed for {account}")
                args += ("--accelerator", "NvidiaTeslaT4")
        if account not in TEMP_ACCOUNTS:
            return default_command(account, *args)
        env = dict(os.environ, PYTHONIOENCODING="utf8", KAGGLE_API_TOKEN=tokens[account])
        return subprocess.run(["kaggle", "kernels", *args], env=env, text=True,
                              encoding="utf8", errors="replace", capture_output=True, timeout=150)
    return command


def do_push(job):
    try:
        result = api.api(job["account"], "push", "-p", str(ROOT / job["folder"]),
                         retry_transport=False)
        response = result.stdout + result.stderr
        if not result.returncode and "successfully pushed" in response.lower():
            version = re.search(r"Kernel version (\d+)", response, re.I)
            return ("submitted", int(version[1]) if version else None)
        if re.search(r"concurren|quota|maximum.*(session|kernel)|too many.*(session|kernel)",
                     response, re.I):
            return ("capacity", response.strip()[-350:])
        if re.search(r"401|403|invalid dataset|permission|not verified", response, re.I):
            return ("failed", response.strip()[-350:])
        return ("submitting", response.strip()[-350:])
    except RuntimeError as error:
        return ("submitting", str(error))


def fill(jobs, blocked):
    per_account = {}
    for (account, device), limit in CAPACITY.items():
        if device == "gpu" and any(
            job["account"] == account and job.get("gpu_hold_until_complete")
            and job["status"] not in {"complete", "collected"} for job in jobs
        ):
            continue
        if time.time() < blocked.get((account, device), 0):
            continue
        used = sum(job["account"] == account and job["device"] == device
                   and job["status"] in ACTIVE for job in jobs)
        if used < limit:
            candidate = next((job for job in jobs if job["account"] == account
                              and job["device"] == device and eligible(job)), None)
            if candidate is None and account not in per_account:
                candidate = next((job for job in jobs if job["account"] != account
                                  and job["device"] == device and eligible(job)
                                  and job.get("pushed_at") is None
                                  and (device == "gpu" or sum(
                                      other["account"] == job["account"]
                                      and other["device"] == device
                                      and other["status"] in ACTIVE for other in jobs)
                                      >= CAPACITY[job["account"], device])), None)
                if candidate is not None:
                    slug = f"{account}/{candidate['slug'].split('/', 1)[1]}"
                    path = ROOT / candidate["folder"] / "kernel-metadata.json"
                    meta = json.loads(path.read_text(encoding="utf8"))
                    meta["id"] = slug
                    temporary = path.with_suffix(".tmp")
                    temporary.write_text(json.dumps(meta, indent=2), encoding="utf8")
                    temporary.replace(path)
                    candidate.update(account=account, slug=slug)
                    api.manifest_save(jobs)
            if candidate is not None:
                previous = per_account.get(account)
                if previous is None or device == "gpu":
                    per_account[account] = candidate
    if not per_account:
        return False
    for job in per_account.values():
        job.update(status="submitting", pushed_at=time.time(), check_at=time.time() + QUEUE_SECONDS)
    api.manifest_save(jobs)
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(do_push, job): job for job in per_account.values()}
        for future in as_completed(futures):
            job = futures[future]
            status, info = future.result()
            if status == "submitted":
                job.update(status=status, version=info, pushed_at=time.time(),
                           check_at=time.time() + QUEUE_SECONDS, accepted_once=True,
                           allow_queue_retry=False, queue_timed_out=False)
                api.emit(f"PUSHED {job['slug']} {job['device']} check={api.show(job['check_at'])}")
            elif status == "capacity":
                job["status"] = "pending"
                blocked[job["account"], job["device"]] = time.time() + RECHECK
                api.emit(f"CAPACITY {job['slug']} {info}")
            else:
                job.update(status=status, issue=info)
                api.emit(f"{status.upper()} {job['slug']} {info}")
            api.manifest_save(jobs)
    return True


def query(job):
    slug = versioned_slug(job)
    result = api.api(job["account"], "status", slug)
    info = result.stdout + result.stderr
    matched = re.search(r"KernelWorkerStatus\.(\w+)", info, re.I)
    if result.returncode or not matched:
        return "UNKNOWN", info.strip()[-350:]
    return matched[1].upper(), ""


def versioned_slug(job):
    version = job.get("version")
    return f"{job['slug']}/{version}" if version else job["slug"]


def cancel(job, tokens):
    # Only use an explicitly scoped ID. CLI version numbers are not session IDs.
    manifest = ROOT / "session_ids.json"
    sources = json.loads(manifest.read_text(encoding="utf8")) if manifest.is_file() else {}
    entry = sources.get(job["slug"], {})
    if not (job.get("version") and entry.get("version") == job["version"]
            and isinstance(entry.get("session_id"), int) and entry["session_id"] > 0):
        return False
    token = tokens.get(job["account"])
    env = dict(os.environ, PYTHONIOENCODING="utf8")
    env.pop("KAGGLE_API_TOKEN", None)
    if job["account"] == "kien1344":
        token = (Path.home() / ".kaggle/profiles/kien1344/access_token").read_text(encoding="utf8").strip()
    if token:
        env["KAGGLE_API_TOKEN"] = token
    script = '''
from kaggle import api
from kagglesdk.kernels.types.kernels_api_service import ApiCancelKernelSessionRequest
import sys
request = ApiCancelKernelSessionRequest()
request.kernel_session_id = int(sys.argv[1])
with api.build_kaggle_client() as client:
    response = client.kernels.kernels_api_client.cancel_kernel_session(request)
    if response.error_message:
        raise RuntimeError(response.error_message)
'''
    response = subprocess.run([sys.executable, "-c", script, str(entry["session_id"])],
                              capture_output=True, env=env, timeout=60)
    if response.returncode:
        api.emit(f"CANCEL_REJECTED {job['slug']}")
        return False
    return True


def handle(job, status, info, tokens):
    now = time.time()
    prior = job["status"]
    job["last_api_check"] = now
    if status == "COMPLETE":
        job["status"] = "complete"
    elif status == "RUNNING":
        job.update(status="running", check_at=max(now + RECHECK,
                   job["pushed_at"] + job["predicted_runtime_sec"]), accepted_once=True)
    elif status in {"QUEUED", "NEW_SCRIPT"}:
        if prior == "cancel_requested":
            job["check_at"] = now + 30
        elif now - job["pushed_at"] < QUEUE_TIMEOUT:
            job.update(status="queued", check_at=job["pushed_at"] + QUEUE_TIMEOUT)
        elif cancel(job, tokens):
            job.update(status="cancel_requested", check_at=now + 30, queue_timed_out=True)
            api.emit(f"CANCEL_REQUESTED {job['slug']}")
        else:
            if not job.get("queue_timed_out"):
                api.emit(f"QUEUED_OVER_2H {job['slug']} cancel requires verified session ID or Kaggle UI")
            job.update(status="cancel_needs_id", check_at=now + RECHECK, queue_timed_out=True)
    elif status in {"CANCEL_ACKNOWLEDGED", "CANCELLED", "CANCELED"}:
        retries = job["retries"] + 1
        may_retry = (
            not job.get("gpu_hold_until_complete")
            and job.get("queue_timed_out", False)
            and retries <= MAX_RETRIES
        )
        job.update(status="pending" if may_retry else "failed", accepted_once=True,
                   allow_queue_retry=may_retry, retries=retries, check_at=None,
                   issue="" if may_retry else "Cancelled; automatic retry is restricted to confirmed queued runs")
        api.emit(f"CANCEL_CONFIRMED {job['slug']} retry_allowed={may_retry}")
        if may_retry and job["device"] == "gpu":
            move_to_cpu(job)
    elif status == "CANCEL_REQUESTED":
        job.update(status="cancel_requested", check_at=now + 30)
    elif status == "ERROR":
        job.update(status="failed", issue=info)
    else:
        job.update(check_at=now + RECHECK, issue=info)
        api.emit(f"STATUS_UNCONFIRMED {job['slug']} {info}")


def collect(job):
    dest = ROOT / "results" / job["folder"]
    path = dest / "metrics.csv"
    if not path.is_file():
        result = api.api(job["account"], "output", versioned_slug(job), "-p", str(dest),
                         "--file-pattern", r"^metrics\.csv$")
        if not path.is_file():
            raise RuntimeError((result.stdout + result.stderr).strip()[-450:])
    with path.open(encoding="utf8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    expected = {(name, part) for name in job["models"] for part in ("Eval", "Eval_C3")}
    actual = {(row["candidate"], row["split"]) for row in rows
              if int(row["seed"]) == job["seed"] and row["fold"] == f'Fold_{job["fold"]}'}
    if len(rows) != len(expected) or actual != expected:
        raise ValueError(f"Invalid result payload {job['slug']}")
    job["status"] = "collected"
    api.emit(f"COLLECTED {job['slug']}")


def watch(jobs, tokens):
    blocked = {}
    while True:
        now = time.time()
        due = [job for job in jobs if job["status"] in ACTIVE and job["check_at"] <= now]
        with ThreadPoolExecutor(max_workers=3) as pool:
            checked = {pool.submit(query, job): job for job in due}
            for future in as_completed(checked):
                job = checked[future]
                try:
                    status, info = future.result()
                except RuntimeError as error:
                    status, info = "UNKNOWN", str(error)
                handle(job, status, info, tokens)
                api.manifest_save(jobs)
                if status in {"COMPLETE", "ERROR"}:
                    api.emit(f"AUDIT {job['slug']} {status}")
        pushed = fill(jobs, blocked)
        for job in jobs:
            if job["status"] == "complete" and job.get("download_at", 0) <= time.time():
                try:
                    collect(job)
                except (RuntimeError, ValueError) as error:
                    job["download_at"] = time.time() + RECHECK
                    api.emit(f"DOWNLOAD_DEFERRED {job['slug']} {error}")
                api.manifest_save(jobs)
        for account in tuple(tokens):
            if all(job["status"] in {"collected", "failed"} for job in jobs if job["account"] == account):
                if any(eligible(job) and job.get("pushed_at") is None
                       and (job["device"] == "cpu" or account in GPU) for job in jobs):
                    continue
                tokens.pop(account)
                api.emit(f"TEMP_CREDENTIAL_RELEASED {account}")
        if pushed:
            continue
        dates = [job["check_at"] for job in jobs if job["status"] in ACTIVE]
        dates.extend(job.get("download_at", 0) for job in jobs if job["status"] == "complete")
        dates.extend(t for t in blocked.values() if t > time.time())
        if not dates:
            api.emit("FINISHED " + str({s: sum(j["status"] == s for j in jobs)
                                       for s in ("collected", "failed", "pending")}))
            return
        wait = max(0, min(dates) - time.time())
        api.emit(f"WAIT submitted={sum(job['status'] in ACTIVE for job in jobs)} "
                 f"pending={sum(job['status'] == 'pending' for job in jobs)} next={wait:.0f}s")
        time.sleep(min(wait, 60))


def fill_reported_tuan_slots(jobs):
    limits = CAPACITY.copy()
    requests = {("tuankietquach", "cpu"): 2}
    blocked = {key: float("inf") for key in limits if key not in requests}
    try:
        for (account, device), extra in requests.items():
            active = sum(job["account"] == account and job["device"] == device
                         and job["status"] in ACTIVE for job in jobs)
            CAPACITY[account, device] = active + extra
        for _ in range(sum(requests.values())):
            if not fill(jobs, blocked):
                break
    finally:
        CAPACITY.update(limits)


def record_running_gpu(jobs, url, version, running_seconds):
    parsed = urlsplit(url)
    versions = parse_qs(parsed.query).get("scriptVersionId", [])
    if parsed.scheme != "https" or parsed.hostname != "www.kaggle.com" or len(versions) != 1:
        raise ValueError("Expected a Kaggle notebook version URL")
    slug = parsed.path.removeprefix("/code/").strip("/")
    job, = (item for item in jobs if item["slug"] == slug and item["device"] == "gpu")
    now = time.time()
    job.update(status="running", version=version, script_version_id=int(versions[0]),
               notebook_url=url, accepted_once=True, allow_queue_retry=False,
               gpu_hold_until_complete=True, pushed_at=now-running_seconds, check_at=now,
               last_api_check=None, issue="")
    api.emit(f"MANUAL_GPU_REGISTERED {slug} scriptVersionId={versions[0]}")


def rerun_missing(jobs, specs):
    assignments = []
    for folder, account in specs:
        job, = (item for item in jobs if item["folder"] == folder)
        if job["status"] != "failed" or (ROOT / "results" / folder / "metrics.csv").is_file():
            raise ValueError(f"Expected a failed notebook without metrics: {folder}")
        if (account, job["device"]) not in CAPACITY:
            raise ValueError(f"Unsupported account or accelerator: {account}/{job['device']}")
        assignments.append((job, account))
    for job, account in assignments:
        slug = f"{account}/{job['slug'].split('/', 1)[1]}"
        path = ROOT / job["folder"] / "kernel-metadata.json"
        metadata = json.loads(path.read_text(encoding="utf8"))
        metadata["id"] = slug
        stage = path.with_suffix(".tmp")
        stage.write_text(json.dumps(metadata, indent=2), encoding="utf8")
        stage.replace(path)
        job.update(account=account, slug=slug, status="pending", allow_queue_retry=True,
                   accepted_once=True, retries=0, check_at=None, pushed_at=None,
                   version=None, issue="", queue_timed_out=False)
        api.emit(f"OPERATOR_RERUN {slug} {job['device']}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--kien1344-extra-cpu", action="store_true")
    parser.add_argument("--fill-tuan-open-slots", action="store_true")
    parser.add_argument("--record-running-gpu")
    parser.add_argument("--record-gpu-version", type=int)
    parser.add_argument("--gpu-running-seconds", type=int, default=0)
    parser.add_argument("--check-job", action="append", default=[])
    parser.add_argument("--audit-accounts", action="store_true")
    parser.add_argument("--hold-cancelled-tuan-tcn", action="store_true")
    parser.add_argument("--cpu-job", action="append", default=[])
    parser.add_argument("--rerun-missing", nargs=2, action="append", default=[],
                        metavar=("FOLDER", "ACCOUNT"))
    args = parser.parse_args()
    if args.kien1344_extra_cpu:
        CAPACITY["kien1344", "cpu"] += 1
    with (ROOT / ".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        path = api.STATE if api.STATE.is_file() else ROOT / "queue.json"
        jobs = json.loads(path.read_text(encoding="utf8"))
        if args.rerun_missing:
            rerun_missing(jobs, args.rerun_missing)
            allowed = {account for _, account in args.rerun_missing}
            for key in tuple(CAPACITY):
                if key[0] not in allowed:
                    del CAPACITY[key]
            api.manifest_save(jobs)
        if args.record_running_gpu:
            if not args.record_gpu_version or args.record_gpu_version < 1:
                parser.error("--record-running-gpu requires the verified Kaggle version number")
            record_running_gpu(jobs, args.record_running_gpu,
                               args.record_gpu_version, args.gpu_running_seconds)
            api.manifest_save(jobs)
        if args.hold_cancelled_tuan_tcn:
            job, = (item for item in jobs if item["folder"] == "tcn-f1-s42")
            if job["status"] not in {"collected", "complete"}:
                job.update(status="failed", allow_queue_retry=False, check_at=None,
                           issue="Cancelled by user; do not resubmit")
                api.manifest_save(jobs)
        for folder in args.cpu_job:
            job, = (item for item in jobs if item["folder"] == folder)
            if job["device"] == "gpu" and eligible(job):
                move_to_cpu(job)
                api.manifest_save(jobs)
        if args.audit_accounts:
            for job in jobs:
                if job["status"] in ACTIVE:
                    job["check_at"] = time.time()
        owners = {job["account"] for job in jobs if job["status"] not in {"collected", "failed"}}
        tokens = {account: getpass.getpass(f"Kaggle token for {account}: ").strip()
                  for account in TEMP_ACCOUNTS if account in owners}
        api.command = send_command(tokens)
        for folder in args.check_job:
            job, = (item for item in jobs if item["folder"] == folder)
            if job["status"] in ACTIVE:
                try:
                    observed, info = query(job)
                except RuntimeError as error:
                    observed, info = "UNKNOWN", str(error)
                api.emit(f"ON_DEMAND_STATUS {job['slug']} {observed}")
                if observed not in {"QUEUED", "NEW_SCRIPT"} or time.time() >= job["check_at"]:
                    handle(job, observed, info, tokens)
            else:
                api.emit(f"ON_DEMAND_STATUS {job['slug']} {job['status']}")
        api.manifest_save(jobs)
        if args.fill_tuan_open_slots:
            fill_reported_tuan_slots(jobs)
        watch(jobs, tokens)
