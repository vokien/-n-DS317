"""Submit independent CPU jobs and collect the paired ensemble inputs."""
import argparse
import msvcrt
import time

from experiment import ACCOUNTS, ROOT, report, template
import dispatch


def collect(job):
    dest = ROOT / "results" / job["folder"]
    file = dest / "ensemble_inputs.npz"
    if not file.is_file():
        dispatch.api.api(job["account"], "output", dispatch.ref(job), "-p", str(dest),
                         "--file-pattern", "^ensemble_inputs[.]npz$")
    if not file.is_file():
        raise RuntimeError(f"Missing predictions for {job['slug']}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--submit-only", action="store_true")
    args = parser.parse_args()
    dispatch.ROOT = dispatch.api.ROOT = ROOT
    dispatch.api.STATE = ROOT / "dispatch_state.json"
    dispatch.ACCOUNTS = ACCOUNTS
    dispatch.SLOTS = dict.fromkeys(ACCOUNTS, 3)
    dispatch.collect = collect
    dispatch.merge_rf = lambda jobs: None
    dispatch.write_report = report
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


