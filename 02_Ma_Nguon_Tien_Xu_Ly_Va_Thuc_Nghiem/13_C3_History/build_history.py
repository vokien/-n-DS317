"""Generate fixed-model C3 experiments with longer causal AIS history."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "12_C3_ETA"


def build(hours, seed):
    template = SOURCE / f"history-hour-{seed}"
    notebook = json.loads((template / "experiment.ipynb").read_text(
        encoding="utf8"
    ))
    cell = notebook["cells"][3]
    code = "".join(cell["source"])
    job = f"history-{hours}h-{seed}"
    replacements = {
        '"60min", min_periods=1': f'"{hours * 60}min", min_periods=1',
        'since = since.where(since.le(1))':
            f'since = since.where(since.le({hours}))',
    }
    for old, new in replacements.items():
        if code.count(old) != 1:
            raise ValueError(f"Expected one anchor: {old}")
        code = code.replace(old, new)
    cell["source"] = code.splitlines(keepends=True)
    notebook["cells"][0]["source"] = [
        f"# DS317 C3 XGBoost with {hours}h causal AIS history\n",
        f"Seed {seed}, three folds. Keep the 1h maximum AIS gap, the C3 "
        "configuration and the 60-minute experiment stopping criterion.\n",
    ]
    job_dir = ROOT / job
    job_dir.mkdir(exist_ok=True)
    for idx, item in enumerate(notebook["cells"]):
        if item["cell_type"] == "code":
            compile("".join(item["source"]), f"{job}:{idx}", "exec")
    (job_dir / "experiment.ipynb").write_text(
        json.dumps(notebook, ensure_ascii=False), encoding="utf8"
    )
    metadata = json.loads((template / "kernel-metadata.json").read_text(
        encoding="utf8"
    ))
    owner = "kien1344" if seed == 999 or (seed == 100 and hours == 12) else "kienvo134"
    metadata.update(
        id=f"{owner}/ds317-c3-{job}", title=f"DS317 C3 {job}"
    )
    (job_dir / "kernel-metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf8"
    )
    return {"folder": str(job_dir)}


if __name__ == "__main__":
    jobs = [build(hours, seed) for hours in (3, 6, 12)
            for seed in (42, 100, 999)]
    (ROOT / "queue.json").write_text(
        json.dumps({"workspace": "ds317", "jobs": jobs}, indent=2),
        encoding="utf8",
    )
    print(f"Compiled {len(jobs)} notebooks")
