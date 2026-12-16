"""Fit OLS on the in-sample exports and report each split independently."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

ROOT = Path(__file__).resolve().parent
SPLITS = ("Fit", "Val_ES", "Val_Cal", "Eval")
SEEDS = (42, 100, 999)
MODELS = ("C3 XGB MAE log", "C3 XGB checkpoint ngắn", "C3 XGB trộn ba checkpoint",
          "G1 XGB MAE log", "C3 Random Forest 350 cây")
OLS_LABELS = ("OLS đủ 5 đầu vào", *(f"OLS bỏ {name}" for name in MODELS))
LABELS = (*MODELS, "Trung bình đều", *OLS_LABELS)
METRICS = ("0–24h", ">24–48h", ">48–72h", ">72–168h", "Gộp ≤168h")


def load_split(jobs, split):
    paths = {j["folder"]: ROOT / "results" / j["folder"] / f"{split}.npz" for j in jobs}
    full, = (j for j in jobs if j["kind"] == "full")
    g1, = (j for j in jobs if j["kind"] == "g1")
    with np.load(paths[full["folder"]]) as a, np.load(paths[g1["folder"]]) as b:
        identity = a["identity"].item()
        if b["identity"].item() != identity:
            raise ValueError(f"Row identity does not match on {split}")
        y = a["target"]
        np.testing.assert_array_equal(y, b["target"])
        full_pred, g1_pred = a["prediction"], b["prediction"]
    forest = np.zeros_like(y, dtype=np.float64)
    cursor = 0
    for job in sorted((j for j in jobs if j["kind"] == "rf"), key=lambda j: j["start"]):
        with np.load(paths[job["folder"]]) as part:
            lo, hi = int(part["tree_start"]), int(part["tree_stop"])
            if part["identity"].item() != identity or lo != cursor or (lo, hi) != (job["start"], job["stop"]):
                raise ValueError(f"RF alignment or tree coverage mismatch: {job['folder']} {split}")
            forest += (hi-lo)*part["prediction"]
            cursor = hi
    if cursor != 350:
        raise ValueError(f"Expected 350 trees, got {cursor}")
    forest = np.maximum(0, np.expm1(np.clip(forest / cursor, -20, 10))).astype(np.float32)
    x = np.column_stack((full_pred, g1_pred, forest)).astype(np.float64, copy=False)
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError(f"Non-finite values on {split}")
    return x, y


def fit_models(x, y):
    models = []
    for i, name in zip((-1, *range(len(MODELS))), OLS_LABELS):
        cols = np.flatnonzero(np.arange(len(MODELS)) != i)
        models.append((name, cols, LinearRegression().fit(x[:, cols], y)))
    return models


def score_split(x, y, fits, fold, seed, split):
    masks = ((y >= 0)&(y <= 24), (y > 24)&(y <= 48), (y > 48)&(y <= 72),
             (y > 72)&(y <= 168), (y >= 0)&(y <= 168))

    def score(label, pred):
        errors = np.abs(y-pred)
        return dict(fold=fold, seed=seed, split=split, candidate=label, **{
            name: float(errors[mask].mean()) if mask.any() else None
            for name, mask in zip(METRICS, masks)
        })

    rows = [score(name, x[:, i]) for i, name in enumerate(MODELS)]
    rows.append(score("Trung bình đều", x.mean(axis=1)))
    for name, cols, model in fits:
        rows.append(score(name, np.maximum(model.predict(x[:, cols]), 0)))
    return rows


def summarize():
    jobs = json.loads((ROOT / "queue.json").read_text(encoding="utf8"))
    rows, weights = [], []
    for fold in (1, 2, 3):
        for seed in SEEDS:
            matching = [j for j in jobs if (j["fold"], j["seed"]) == (fold, seed)]
            if not all((ROOT/"results"/j["folder"]/"Fit.npz").is_file() for j in matching):
                continue
            x, y = load_split(matching, "Fit")
            fits = fit_models(x, y)
            rows.extend(score_split(x, y, fits, fold, seed, "Fit"))
            for label, cols, fit in fits:
                weights.append(dict(fold=fold, seed=seed, candidate=label, fit_rows=len(y),
                                    intercept=float(fit.intercept_), rank=int(fit.rank_),
                                    coefficients={MODELS[i]: float(w) for i,w in zip(cols,fit.coef_)}))
            del x, y
            for split in SPLITS[1:]:
                if all((ROOT/"results"/j["folder"]/f"{split}.npz").is_file() for j in matching):
                    x, y = load_split(matching, split)
                    rows.extend(score_split(x, y, fits, fold, seed, split))
                    del x, y
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    frame = pd.DataFrame(rows, columns=["fold", "seed", "split", "candidate", *METRICS])
    frame.to_csv(out / "mae_by_seed_and_split.csv", index=False)
    (out / "ols_coefficients.json").write_text(json.dumps(weights, ensure_ascii=False, indent=2), encoding="utf8")
    lines = ["# OLS học trên Fit", "", "MAE (giờ) trên Eval. Mỗi ô lấy trung bình đều của ba seed."]
    for fold in (1, 2, 3):
        lines += ["", f"## Fold {fold}", "", "| Thực nghiệm | " + " | ".join(METRICS) + " |",
                  "|---|---:|---:|---:|---:|---:|"]
        for label in LABELS:
            values = frame[(frame.fold == fold) & (frame.split == "Eval") & (frame.candidate == label)]
            missing = set(SEEDS) - set(values.seed)
            if missing:
                label += " · thiếu seed " + ", ".join(map(str, sorted(missing)))
                cells = ["Chưa đủ dữ liệu"] * len(METRICS)
            else:
                cells = [f"{values[key].mean():.3f}".replace(".", ",")
                         if values[key].notna().all() else "Chưa đủ dữ liệu" for key in METRICS]
            lines.append("| " + " | ".join([label, *cells]) + " |")
    (out / "tong_hop_mae.md").write_text("\n".join(lines)+"\n", encoding="utf8")


if __name__ == "__main__":
    summarize()
