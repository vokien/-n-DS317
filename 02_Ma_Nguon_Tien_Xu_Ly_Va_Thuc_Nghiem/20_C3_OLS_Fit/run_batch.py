"""Submit independent CPU jobs and collect the paired ensemble inputs."""
import argparse
import msvcrt
import time

from build_notebooks import ACCOUNTS, ROOT, SPLITS, base as template
from summarize import summarize
import dispatch


def collect(job):
    dest = ROOT / "results" / job["folder"]
    names = {f"{split}.npz" for split in SPLITS}
    missing = {name for name in names if not (dest / name).is_file()}
    if missing:
        pattern = "^(" + "|".join(name.replace(".", "[.]") for name in sorted(missing)) + ")$"
        dispatch.api.api(job["account"], "output", dispatch.ref(job), "-p", str(dest),
                         "--file-pattern", pattern)
    if not all((dest / name).is_file() for name in names):
        raise RuntimeError(f"Missing predictions for {job['slug']}")



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--submit-only", action="store_true")
    args = parser.parse_args()
    if (ROOT / "BATCH_SUSPENDED").exists():
        raise SystemExit("Batch suspended due to leakage.")
    dispatch.ROOT = dispatch.api.ROOT = ROOT
    dispatch.api.STATE = ROOT / "dispatch_state.json"
    dispatch.ACCOUNTS = ACCOUNTS
    dispatch.SLOTS = dict.fromkeys(ACCOUNTS, 5)
    dispatch.collect = collect
    dispatch.merge_rf = lambda jobs: None
    dispatch.write_report = lambda jobs: summarize()
    original_push = dispatch.push

    def push(job):
        status, version, message = original_push(job)
        if status not in {"submitted", "cap"}:
            message = "Push unconfirmed; verify exact Kaggle slug before retrying."
        return status, version, message

    dispatch.push = push
    original_fill = dispatch.fill

    def fill(jobs, blocked):
        pending = {j["folder"] for j in jobs if j["status"] == "pending"}
        sent = original_fill(jobs, blocked)
        for job in jobs:
            if job["folder"] in pending and job["status"] == "submitted":
                job["check_at"] = job["pushed_at"] + job["predicted_runtime_sec"]
        if sent:
            dispatch.api.manifest_save(jobs)
        return sent

    dispatch.fill = fill
    with (ROOT / ".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        jobs = template.load(dispatch.api.STATE if dispatch.api.STATE.exists() else ROOT / "queue.json")
        for job in jobs:
            if "source_evidence" not in job:
                job["source_evidence"] = "Prior C3 fold and seed workload plus four-split prediction export"
                job["predicted_runtime_sec"] = round(job["predicted_runtime_sec"] * 1.2)
                job.update(pushed_at=None, check_at=None, last_api_check=None, retries=0)
        dispatch.api.command = dispatch.command_for(dispatch.credentials(ACCOUNTS))
        dispatch.api.manifest_save(jobs)
        if args.submit_only:
            for job in jobs:
                if job["status"] != "submitting":
                    continue
                reply = dispatch.api.api(job["account"], "status", job["slug"])
                output = reply.stdout + reply.stderr
                if reply.returncode and "kernels.get" in output:
                    listed = dispatch.api.api(job["account"], "list", "--mine", "--search",
                                              job["slug"].split("/")[1], "--csv")
                    if not listed.returncode and job["slug"] not in listed.stdout:
                        job["status"] = "pending"
                elif reply.returncode and "404" in output:
                    job["status"] = "pending"
                elif not reply.returncode and "KernelWorkerStatus." in output:
                    job["check_at"] = time.time() + job["predicted_runtime_sec"]
                    job["status"] = "submitted"
            dispatch.api.manifest_save(jobs)
            blocked = {}
            while fill(jobs, blocked):
                pass
        else:
            dispatch.watch(jobs)


if __name__ == "__main__":
    main()





