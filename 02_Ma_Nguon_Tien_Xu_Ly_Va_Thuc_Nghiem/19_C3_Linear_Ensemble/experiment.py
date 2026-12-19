"""Export matching XGBoost predictions, then fit OLS and leave-one-out blends."""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.linear_model import LinearRegression

ROOT = Path(__file__).resolve().parent
PREVIOUS = ROOT.parent / "17_C3_ETA_Refinement"
sys.path.insert(0, str(PREVIOUS))
import build as template

ACCOUNTS = (*template.ACCOUNTS, "trnhnglnh")
SEEDS = (42, 100, 999)
MODELS = ("C3 XGB MAE log", "C3 XGB ngan", "C3 XGB tron ba", "G1 XGB MAE log", "C3 RF 350")
LABELS = (*MODELS, "Trung binh deu", "OLS day du", *(f"OLS bo {m}" for m in MODELS))
EXPORT = '''
                    np.savez_compressed("/kaggle/working/ensemble_inputs.npz",
                        cal=export_cal[co], eval=export_eval[eo],
                        y_cal=y_vcal_true[co], y_eval=y_eval_true[eo],
                        cal_hash=ch, eval_hash=eh)
'''


def build():
    jobs = []
    for fold in (3, 2, 1):
        for seed in SEEDS:
            for kind in ("full", "g1"):
                owner = ACCOUNTS[len(jobs) % len(ACCOUNTS)]
                nb = template.xgb_notebook(fold, seed, "checkpoints")
                if kind == "g1":
                    template.write_cell(nb, 1, template.source(nb, 1) + "\nGROUPS = [1]\n")
                    columns = '''                    export_cal = cal_pred[:, :1]
                    export_eval = ev_pred[:, :1]
'''
                else:
                    columns = '''                    three_cal = np.einsum("ij,ij->i", cal_pred, weights[bins_cal])
                    export_cal = np.column_stack((cal_pred[:,0], cal_pred[:,2], three_cal))
                    export_eval = np.column_stack((ev_pred[:,0], ev_pred[:,2], candidates[-2][1]))
'''
                engine = template.source(nb, 2)
                anchor = "                for name, pred in candidates:"
                template.write_cell(nb, 2, template.edit(engine, anchor, columns + EXPORT + anchor))
                stem = f"{kind}-f{fold}-s{seed}"
                folder = ROOT / stem
                folder.mkdir(exist_ok=True)
                nb["cells"][0]["source"] = [f"# DS317 Linear ETA {stem}\n"]
                (folder / "experiment.ipynb").write_text(json.dumps(nb, ensure_ascii=False), encoding="utf8")
                meta = template.load(PREVIOUS / f"checkpoints-f{fold}-s{seed}" / "kernel-metadata.json")
                slug = f"{owner}/ds317-c3-linear-eta-{stem}"
                meta.update(id=slug, title=f"DS317 C3 Linear ETA {stem}")
                (folder / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf8")
                jobs.append(dict(folder=stem, slug=slug, account=owner, kind=kind,
                                 fold=fold, seed=seed, status="pending", predicted_runtime_sec=2400+1400*fold))
    (ROOT / "queue.json").write_text(json.dumps(jobs, indent=2), encoding="utf8")
    print(f"Built {len(jobs)} CPU notebooks")


def hashes(data):
    return tuple(data[k].item() for k in ("cal_hash", "eval_hash"))


def forest(fold, seed, control):
    jobs = template.load(PREVIOUS / "queue.json")
    parts = sorted((j for j in jobs if j["kind"] == "rf" and
                    (j["fold"], j["seed"]) == (fold, seed)), key=lambda j:j["start"])
    values = [np.zeros_like(control[f"y_{split}"], dtype=float) for split in ("cal", "eval")]
    cursor = 0
    for job in parts:
        with np.load(PREVIOUS / "results" / job["folder"] / "rf_refine.npz") as part:
            start, end = int(part["tree_start"]), int(part["tree_stop"])
            if start != cursor or (start, end) != (job["start"], job["stop"]) or hashes(part) != hashes(control):
                raise ValueError(f"Mismatched RF part {job['folder']}")
            for array, split in zip(values, ("cal", "eval")):
                array += part[split] * (end-start)
            cursor = end
    if cursor != 350:
        raise ValueError(f"Expected 350 trees, got {cursor}")
    return [np.maximum(0, np.expm1(np.clip(x / cursor, -20, 10))).astype(np.float32)
            for x in values]


def evaluate(fold, seed, full, g1):
    with np.load(full) as a, np.load(g1) as b:
        if hashes(a) != hashes(b):
            raise ValueError(f"XGB alignment mismatch {fold=} {seed=}")
        for stage in ("cal", "eval"):
            np.testing.assert_array_equal(a[f"y_{stage}"], b[f"y_{stage}"])
        rf_cal, rf_eval = forest(fold, seed, a)
        y_cal, y = a["y_cal"], a["y_eval"]
        train = np.column_stack((a["cal"], b["cal"], rf_cal))
        test = np.column_stack((a["eval"], b["eval"], rf_eval))
    valid = np.isfinite(y_cal) & np.isfinite(train).all(axis=1)
    if not np.isfinite(y).all() or not np.isfinite(test).all() or valid.sum() <= len(MODELS):
        raise ValueError("Invalid inputs for OLS or paired evaluation")
    masks = ((0 <= y)&(y <= 24), (24 < y)&(y <= 48), (48 < y)&(y <= 72),
             (72 < y)&(y <= 168), (0 <= y)&(y <= 168))
    metrics, weights = [], []

    def record(label, pred):
        err = np.abs(y - pred)
        metrics.append([fold, seed, label, *[float(err[mask].mean()) for mask in masks]])

    for i, label in enumerate(MODELS):
        record(label, test[:, i])
    record("Trung binh deu", np.maximum(test.mean(axis=1), 0))
    for i in (-1, *range(len(MODELS))):
        cols = np.flatnonzero(np.arange(len(MODELS)) != i)
        label = LABELS[len(MODELS)+2+i]
        fit = LinearRegression().fit(train[valid][:, cols], y_cal[valid])
        record(label, np.maximum(fit.predict(test[:, cols]), 0))
        weights.append(dict(fold=fold, seed=seed, candidate=label, val_rows=int(valid.sum()),
                            intercept=fit.intercept_, rank=int(fit.rank_),
                            coefficients={MODELS[j]: float(w) for j,w in zip(cols,fit.coef_)}))
    return metrics, weights


def report(jobs):
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    scores, weights = [], []
    collected = {(j["fold"], j["seed"], j["kind"]): j for j in jobs if j["status"] == "collected"}
    for fold in (1, 2, 3):
        for seed in SEEDS:
            if all((fold, seed, k) in collected for k in ("full", "g1")):
                paths = [results / collected[fold, seed, k]["folder"] / "ensemble_inputs.npz"
                         for k in ("full", "g1")]
                rows, coefficients = evaluate(fold, seed, *paths)
                scores.extend(rows)
                weights.extend(coefficients)
    cols = ("0–24h", ">24–48h", ">48–72h", ">72–168h", "Gộp ≤168h")
    with (results / "eval_mae.csv").open("w", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["fold", "seed", "candidate", *cols])
        writer.writerows(scores)
    (results / "ols_coefficients.json").write_text(json.dumps(weights, indent=2), encoding="utf8")
    lines = ["# MAE ensemble C3", "", "MAE (giờ) trên Eval. OLS fit trên Val_Cal.",
             "Cấu hình trộn ba checkpoint cũng học trọng số bên trong trên Val_Cal."]
    for fold in (1, 2, 3):
        lines += ["", f"## Fold {fold}", "", "| Thực nghiệm | " + " | ".join(cols) + " |",
                  "|---|---:|---:|---:|---:|---:|"]
        for candidate in LABELS:
            by_seed = {s: v for f, s, name, *v in scores if (f, name) == (fold, candidate)}
            missing = set(SEEDS) - by_seed.keys()
            if missing:
                candidate += " · thiếu seed " + ", ".join(map(str, sorted(missing)))
                row = ["Chưa đủ dữ liệu"] * 5
            else:
                row = [f"{v:.3f}".replace(".", ",") for v in np.mean(list(by_seed.values()), axis=0)]
            lines.append("| " + " | ".join((candidate, *row)) + " |")
    (results / "tong_hop_mae.md").write_text("\n".join(lines) + "\n", encoding="utf8")


if __name__ == "__main__":
    build()

