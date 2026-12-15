"""Resume the originating Codex thread after the Kaggle watcher exits."""
import argparse
import csv
import shutil
import subprocess
import time
from pathlib import Path

import psutil

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
JOBS = ("calibration", "g1", "g1-g4", "without-g2", "objective")


def complete_jobs():
    jobs = []
    for job in JOBS:
        file = RESULTS / job / "metrics.csv"
        if not file.is_file():
            continue
        with file.open(newline="", encoding="utf8") as handle:
            rows = list(csv.DictReader(handle))
        keys = {(r["seed"], r["fold"]) for r in rows if r["split"] == "Eval"}
        if len(keys) == 9:
            jobs.append(job)
    return jobs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pid", type=int)
    parser.add_argument("thread_id")
    args = parser.parse_args()
    codex = shutil.which("codex")
    if codex is None:
        raise SystemExit("Codex CLI not found")
    if psutil.pid_exists(args.pid):
        watcher = psutil.Process(args.pid)
        if not any(Path(arg).name == "watch_experiments.py"
                   for arg in watcher.cmdline()):
            raise SystemExit("PID does not belong to the experiment watcher")
        print(f"Waiting for watcher PID {args.pid}", flush=True)
        while watcher.is_running():
            time.sleep(20)

    RESULTS.mkdir(exist_ok=True)
    jobs = complete_jobs()
    output = RESULTS / "codex_followup.md"
    if output.is_file() and output.stat().st_size > 0:
        print(f"Existing follow-up: {output}", flush=True)
        return
    prompt = (
        "Watcher Kaggle DS317 đã kết thúc. Hãy đọc kết quả trong "
        f"{RESULTS}. Các nhánh có đủ Eval 9 lượt: {jobs}. "
        "Đối chiếu với C3_Full_Log1p + XGBoost trên bốn khoảng ETA tới 168h, "
        "phân biệt Val_ES và Eval, nêu nhánh thiếu hoặc lỗi nếu có, "
        "và đề xuất thực nghiệm kế tiếp dựa trên số liệu. "
        "Chỉ đọc dữ liệu, phân tích và trả lời bằng tiếng Việt. "
        "Không đẩy job hoặc sửa notebook trong lượt này."
    )
    args_cli = [
        codex, "exec", "--sandbox", "read-only", "--skip-git-repo-check",
        "--output-last-message", str(output), "resume", args.thread_id, "-",
    ]
    print(f"Resuming Codex thread {args.thread_id}; jobs={jobs}", flush=True)
    result = subprocess.run(
        args_cli, input=prompt, text=True, encoding="utf8",
        errors="replace", capture_output=True, timeout=600,
    )
    if result.returncode:
        if "already has an active writer" not in result.stderr:
            raise RuntimeError(result.stderr.strip())
        print("Thread is open; starting a separate Codex turn", flush=True)
        subprocess.run(
            [*args_cli[:-3], "-"], input=prompt, text=True,
            encoding="utf8", check=True, timeout=600,
        )
    if not output.is_file() or not output.stat().st_size:
        raise RuntimeError("Codex returned no follow-up report")


if __name__ == "__main__":
    main()
