"""Compare all equal-weight pairs on aligned held-out predictions."""
import csv
from itertools import combinations
from statistics import mean

import numpy as np

from experiment import ROOT, SEEDS, forest, hashes

MODELS = ("C3 MAE log", "C3 checkpoint ngắn", "C3 trộn ba checkpoint",
          "G1 MAE log", "Random Forest 350 cây")
METRICS = ("0–24h", ">24–48h", ">48–72h", ">72–168h", "Gộp ≤168h")
PAIRS = tuple(combinations(range(len(MODELS)), 2))


def evaluate(fold, seed):
    prefix = ROOT / "results"
    with np.load(prefix / f"full-f{fold}-s{seed}" / "ensemble_inputs.npz") as full, \
         np.load(prefix / f"g1-f{fold}-s{seed}" / "ensemble_inputs.npz") as g1:
        if hashes(full) != hashes(g1):
            raise ValueError(f"Row mismatch: {fold=}, {seed=}")
        y = full["y_eval"]
        np.testing.assert_array_equal(y, g1["y_eval"])
        _, rf = forest(fold, seed, full)
        preds = np.column_stack((full["eval"], g1["eval"], rf))
    if not np.isfinite(y).all() or not np.isfinite(preds).all():
        raise ValueError(f"Nonfinite values: {fold=}, {seed=}")
    masks = ((0 <= y)&(y <= 24), (24 < y)&(y <= 48), (48 < y)&(y <= 72),
             (72 < y)&(y <= 168), (0 <= y)&(y <= 168))
    if not all(m.any() for m in masks):
        raise ValueError(f"Missing ETA band: {fold=}, {seed=}")
    scores = {}
    for a, b in PAIRS:
        error = np.abs((preds[:, a] + preds[:, b]) * 0.5 - y)
        scores[a, b] = [float(error[m].mean()) for m in masks]
    return scores


def main():
    scores = {(fold, seed): evaluate(fold, seed) for fold in (1, 2, 3) for seed in SEEDS}
    destination = ROOT / "results"
    with (destination / "pairwise_mae_by_seed.csv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("fold", "seed", "model_a", "model_b", *METRICS))
        for (fold, seed), pair_scores in scores.items():
            for (a,b), values in pair_scores.items():
                writer.writerow((fold, seed, MODELS[a], MODELS[b], *values))
    lines = ["# Ensemble 50/50 theo từng cặp", "",
             "MAE (giờ) trên Eval, lấy trung bình đều ba seed 42, 100 và 999."]
    for fold in (1, 2, 3):
        lines += ["", f"## Fold {fold}", "", "| Thực nghiệm | " + " | ".join(METRICS) + " |",
                  "|---|---:|---:|---:|---:|---:|"]
        rows = {pair: [mean(column) for column in zip(*(scores[fold, seed][pair] for seed in SEEDS))]
                for pair in PAIRS}
        best = [min(column) for column in zip(*rows.values())]
        for (a,b), values in sorted(rows.items(), key=lambda item: item[1][-1]):
            cells = [f"{v:.3f}".replace(".", ",") for v in values]
            cells = [f"**{s}**" if v == low else s for s,v,low in zip(cells,values,best)]
            lines.append("| " + " | ".join((f"{MODELS[a]} + {MODELS[b]}", *cells)) + " |")
    (destination / "pairwise_mae.md").write_text("\n".join(lines)+"\n", encoding="utf8")


if __name__ == "__main__":
    main()
