"""Collect Kaggle metrics and write the three-fold DS317 comparison."""
import csv
import json
import os
import subprocess
import time
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
COLS = ("mae_h1", "mae_h2", "mae_h3", "mae_h4", "pooled_mae")
SEEDS = {42, 100, 999}
LABELS = {
    "physical_residual": "Phần dư ETA vật lý",
    "history-hour": "Lịch sử AIS 60 phút",
    "ordinal_soft_gate": "Nhiều ngưỡng có thứ tự",
    "c3-xgb": "C3 + XGBoost",
    "approach-xgb": "C3 + đặc trưng 5 bản tin",
    "soft_gate": "Soft-gate 24h",
}
MAIN = ("physical_residual", "history-hour", "ordinal_soft_gate")


def write_report(paths):
    scores = {}
    reference = next(ROOT.parent.glob("11_C3*")) / "results"
    control_files = [
        path for path in reference.glob("*/metrics.csv")
        if path.parent.name.startswith(("c3-xgb-", "approach-xgb-",
                                        "soft-gate-"))
    ]
    for path in [*paths, *control_files]:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["split"] != "Eval":
                    continue
                name = row["candidate"]
                if path.parent.name.startswith("history-hour-"):
                    name = "history-hour"
                if name.startswith(("history-hour-", "c3-xgb-",
                                    "approach-xgb-")):
                    name = name.rsplit("-", 1)[0]
                if path in paths and name not in MAIN:
                    continue
                if name not in LABELS:
                    continue
                group = scores.setdefault((row["fold"], name), {})
                seed = int(row["seed"])
                if seed in group:
                    raise ValueError(f"Duplicate seed: {row['fold']} {name}")
                group[seed] = [float(row[col]) for col in COLS]

    lines = [
        "# Kết quả thực nghiệm ETA",
        "",
        "MAE Eval tính bằng giờ trên các dòng trong từng khoảng của mỗi seed, "
        "sau đó lấy trung bình đều ba seed 42, 100 và 999. "
        "Cột gộp tính trực tiếp trên toàn bộ dòng từ 0 đến 168 giờ.",
    ]
    complete = True
    for fold in ("Fold_1", "Fold_2", "Fold_3"):
        lines.extend([
            "", f"## {fold}", "",
            "| Thực nghiệm | 0–24h | >24–48h | >48–72h | >72–168h | Gộp ≤168h |",
            "|---|---:|---:|---:|---:|---:|",
        ])
        for key, label in LABELS.items():
            rows = scores.get((fold, key), {})
            missing = SEEDS - rows.keys()
            if missing:
                seeds = ", ".join(map(str, sorted(missing)))
                values = ["Chưa đủ"] * len(COLS)
                label += f" (thiếu {seeds})"
                complete &= key not in MAIN
            else:
                values = [f"{mean(col):.3f}".replace(".", ",")
                          for col in zip(*rows.values())]
            lines.append("| " + " | ".join([label, *values]) + " |")
    report = ROOT / "results" / "tong_hop_mae.md"
    report.write_text("\n".join(lines) + "\n", encoding="utf8")
    return complete


def main():
    profile = Path.home() / ".kaggle/profiles/kien1344/access_token"
    token = profile.read_text(encoding="utf8").strip()
    jobs = sorted(ROOT.glob("*/kernel-metadata.json"))
    if len(jobs) != 9:
        raise ValueError("Expected nine ETA jobs")
    start = time.monotonic()
    while time.monotonic() - start < 28800:
        paths = []
        for job in jobs:
            slug = json.loads(job.read_text(encoding="utf-8-sig"))["id"]
            dest = ROOT / "results" / job.parent.name
            path = dest / "metrics.csv"
            if not path.is_file():
                env = dict(os.environ, PYTHONIOENCODING="utf8")
                env.pop("KAGGLE_API_TOKEN", None)
                if slug.startswith("kien1344/"):
                    env["KAGGLE_API_TOKEN"] = token
                try:
                    subprocess.run(
                        ["kaggle", "kernels", "output", slug, "-p", str(dest),
                         "--file-pattern", r"^metrics\.csv$"],
                        env=env, capture_output=True, timeout=90,
                    )
                except subprocess.TimeoutExpired:
                    print(f"DOWNLOAD_TIMEOUT {slug}", flush=True)
            if path.is_file():
                paths.append(path)

        complete = write_report(paths)
        elapsed = int(time.monotonic() - start)
        print(f"[{time.strftime('%H:%M:%S')}] PID={os.getpid()} "
              f"metrics={len(paths)}/9 elapsed={elapsed}s next=180s",
              flush=True)
        if complete and len(paths) == 9:
            print("RESULT_READY all 9 ETA jobs", flush=True)
            return
        time.sleep(180)
    raise SystemExit("Deadline reached before all nine CSVs were available")


if __name__ == "__main__":
    main()
