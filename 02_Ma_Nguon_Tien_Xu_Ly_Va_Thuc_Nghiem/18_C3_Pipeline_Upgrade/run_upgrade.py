"""Submit the upgrade batch and collect output on the predicted completion schedule."""
import csv
import msvcrt
import time
from statistics import mean

from build_upgrade import ACCOUNTS, PREVIOUS, ROOT, c3
import dispatch as runner

CANDIDATES = (
    "disagreement_two_checkpoint", "weighted_two_checkpoint", "ais_two_checkpoint",
    "three_checkpoint", "disagreement_global_mix", "disagreement_grouped_mix",
)


def report(_jobs):
    values = {}
    for path in (ROOT / "results").glob("*/metrics.csv"):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if row["split"] == "Eval" and row["candidate"] in CANDIDATES:
                    key = row["fold"], row["candidate"], int(row["seed"])
                    if key in values:
                        raise ValueError(f"Duplicate metrics: {key}")
                    values[key] = [float(row[score]) for score in runner.SCORES]
    lines = ["# MAE C3 Pipeline Upgrade", "",
             "MAE (h) on Eval rows per actual ETA band, averaged equally across seeds 42, 100 and 999."]
    for fold in range(1, 4):
        lines.extend(["", f"## Fold {fold}", "",
                      "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |",
                      "|---|---:|---:|---:|---:|---:|"])
        for name in CANDIDATES:
            keys = [(f"Fold_{fold}", name, seed) for seed in (42, 100, 999)]
            missing = [key[2] for key in keys if key not in values]
            label = name if not missing else f"{name} · thiếu seed {', '.join(map(str, missing))}"
            scores = ["Chưa đủ dữ liệu"] * 5 if missing else [
                f"{mean(column):.3f}" for column in zip(*(values[key] for key in keys))
            ]
            lines.append("| " + " | ".join([label, *scores]) + " |")
    target = ROOT / "results" / "tong_hop_mae.md"
    target.parent.mkdir(exist_ok=True)
    temporary = target.with_suffix(".tmp")
    temporary.write_text("\n".join(lines) + "\n", encoding="utf8")
    temporary.replace(target)


def main():
    runner.ROOT = runner.api.ROOT = ROOT
    runner.api.STATE = ROOT / "dispatch_state.json"
    runner.ACCOUNTS = ACCOUNTS
    runner.SLOTS = dict.fromkeys(ACCOUNTS, 5)
    runner.write_report = report
    push = runner.push

    def push_with_estimate(job):
        state, version, message = push(job)
        if state == "submitted":
            # The scheduler uses this estimate from the previous matching C3 run.
            job["source_evidence"] += f"; runtime estimate {job['predicted_runtime_sec']}s"
        return state, version, message

    runner.push = push_with_estimate
    fill = runner.fill

    def fill_slots(jobs, blocked):
        sent = False
        while fill(jobs, blocked):
            sent = True
            for job in jobs:
                if job["status"] == "submitted":
                    job["check_at"] = job["pushed_at"] + job["predicted_runtime_sec"]
            runner.api.manifest_save(jobs)
        return sent

    runner.fill = fill_slots
    with (ROOT / ".dispatch.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        path = runner.api.STATE if runner.api.STATE.exists() else ROOT / "queue.json"
        jobs = c3.load(path)
        runner.api.command = runner.command_for(runner.credentials(ACCOUNTS))
        runner.api.manifest_save(jobs)
        runner.api.emit(f"START batch={len(jobs)} accounts={len(ACCOUNTS)}")
        runner.watch(jobs)


if __name__ == "__main__":
    main()
