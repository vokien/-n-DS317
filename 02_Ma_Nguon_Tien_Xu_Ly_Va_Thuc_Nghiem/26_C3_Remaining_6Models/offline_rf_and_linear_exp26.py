"""Compute offline Exp 17 rf_blend_* and Exp 19 Linear/Equal-Weight blends."""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


ROOT = Path(__file__).resolve().parent
BASE_DIR = ROOT.parent
EXP17_DIR = BASE_DIR / "17_C3_ETA_Refinement"
MODELS_6 = (
    ("LightGBM", "lgb"),
    ("CatBoost", "cat"),
    ("Bi-LSTM", "bilstm"),
    ("PatchTST", "patchtst"),
    ("TFT", "tft"),
    ("ST-GNN", "stgnn"),
)
SOURCE_NAMES = (
    "C3_mae_log",
    "C3_short",
    "C3_three_ckpt",
    "G1_mae_log",
    "C3_RF_350",
)


def horizon_masks(y: np.ndarray) -> tuple[np.ndarray, ...]:
    """Return 4 disjoint <=168h band masks plus the pooled [0, 168] mask."""
    return (
        (y >= 0.0) & (y <= 24.0),
        (y > 24.0) & (y <= 48.0),
        (y > 48.0) & (y <= 72.0),
        (y > 72.0) & (y <= 168.0),
        (y >= 0.0) & (y <= 168.0),
    )


def score_prediction_idx(
    model_name: str,
    variant: str,
    candidate_tag: str,
    fold_name: str,
    seed: int,
    y_band_vals: tuple[np.ndarray, ...],
    band_idx: tuple[np.ndarray, ...],
    pred: np.ndarray,
) -> dict[str, Any]:
    """Compute exact 5 MAE columns using precomputed Eval band index arrays."""
    maes = [
        float(np.abs(pred[idx] - y_v).mean())
        for idx, y_v in zip(band_idx, y_band_vals)
    ]
    p_scope = pred[band_idx[4]]
    y_scope = y_band_vals[4]
    return {
        "seed": int(seed),
        "fold": fold_name,
        "split": "Eval",
        "model": model_name,
        "variant": variant,
        "candidate_tag": candidate_tag,
        "candidate": f"{model_name}|{candidate_tag}",
        "mae_h1": maes[0],
        "mae_h2": maes[1],
        "mae_h3": maes[2],
        "mae_h4": maes[3],
        "pooled_mae": maes[4],
        "macro_mae": float(np.mean(maes[:4])),
        "within_3h_pct": float(
            100.0 * (np.abs(p_scope - y_scope) <= 3.0).mean()
        ),
    }


def load_rf_fold_seed(
    fold: int, seed: int, cal_hash: str, eval_hash: str
) -> tuple[np.ndarray, np.ndarray]:
    """Assemble 350 RF trees from 17_C3_ETA_Refinement shards & verify hashes."""
    queue = json.loads((EXP17_DIR / "queue.json").read_text(encoding="utf8"))
    parts = sorted(
        (
            j
            for j in queue
            if j["kind"] == "rf" and (j["fold"], j["seed"]) == (fold, seed)
        ),
        key=lambda j: int(j["start"]),
    )
    if not parts:
        raise RuntimeError(f"Missing RF shards for Fold_{fold} seed={seed}")

    agg_cal = None
    agg_eval = None
    cursor = 0
    for job in parts:
        fpath = EXP17_DIR / "results" / job["folder"] / "rf_refine.npz"
        with np.load(fpath, allow_pickle=False) as part:
            if (
                part["cal_hash"].item(),
                part["eval_hash"].item(),
            ) != (cal_hash, eval_hash):
                raise ValueError(
                    f"RF hash mismatch on {job['folder']} (f{fold}-s{seed})"
                )
            lo, hi = int(part["tree_start"]), int(part["tree_stop"])
            if lo != cursor or (lo, hi) != (int(job["start"]), int(job["stop"])):
                raise ValueError(f"Unexpected tree range in {job['folder']}")
            if agg_cal is None:
                agg_cal = np.zeros_like(part["cal"], dtype=np.float64)
                agg_eval = np.zeros_like(part["eval"], dtype=np.float64)
            agg_cal += part["cal"] * (hi - lo)
            agg_eval += part["eval"] * (hi - lo)
            cursor = hi
    if cursor != 350:
        raise ValueError(f"Expected 350 trees, got {cursor}")

    rf_cal = np.maximum(
        0.0, np.expm1(np.clip(agg_cal / cursor, -20.0, 10.0))
    ).astype(np.float64)
    rf_eval = np.maximum(
        0.0, np.expm1(np.clip(agg_eval / cursor, -20.0, 10.0))
    ).astype(np.float64)
    return rf_cal, rf_eval


def run_offline() -> None:
    """Evaluate Exp 17 rf_blend_* and Exp 19 OLS/equal blends for 6 models."""
    rows: list[dict[str, Any]] = []
    ols_meta: list[dict[str, Any]] = []
    res_dir = ROOT / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    jobs_res = res_dir / "jobs"

    for fold in (1, 2, 3):
        fold_name = f"Fold_{fold}"
        for seed in (42, 100, 999):
            print(f"[OFFLINE] {fold_name} seed={seed}...", flush=True)
            tgt_path = (
                jobs_res
                / f"cpu-lgb-c3_export-s{seed}"
                / f"pred_targets_{fold_name}.npz"
            )
            with np.load(tgt_path) as td:
                y_cal = td["y_cal"].astype(np.float64)
                y_eval = td["y_eval"].astype(np.float64)
                ch = td["cal_hash"].item()
                eh = td["eval_hash"].item()

            ev_masks = horizon_masks(y_eval)
            band_idx = tuple(np.flatnonzero(m) for m in ev_masks)
            y_band_vals = tuple(y_eval[idx].astype(np.float32) for idx in band_idx)

            rf_cal, rf_eval = load_rf_fold_seed(fold, seed, ch, eh)

            w_cal = np.zeros(len(y_cal), dtype=np.float64)
            for bmask in horizon_masks(y_cal)[:4]:
                w_cal[bmask] = 1.0 / (4.0 * float(bmask.sum()))
            scoped = w_cal > 0.0
            grid = np.linspace(0.0, 0.5, 11)

            for model_name, mslug in MODELS_6:
                c3_dir = (
                    f"dl4-c3_export-s{seed}"
                    if mslug in ("bilstm", "patchtst", "tft", "stgnn")
                    else f"cpu-{mslug}-c3_export-s{seed}"
                )
                g1_dir = (
                    f"dl4-g1-s{seed}"
                    if mslug in ("bilstm", "patchtst", "tft", "stgnn")
                    else f"cpu-{mslug}-g1-s{seed}"
                )
                c3_path = jobs_res / c3_dir / f"pred_c3_{mslug}_{fold_name}.npz"
                g1_path = jobs_res / g1_dir / f"pred_g1_{mslug}_{fold_name}.npz"
                with np.load(c3_path) as c3d, np.load(g1_path) as g1d:
                    if (c3d["cal_hash"].item(), c3d["eval_hash"].item()) != (
                        ch,
                        eh,
                    ):
                        raise ValueError(f"Hash mismatch in {c3_path}")
                    if (g1d["cal_hash"].item(), g1d["eval_hash"].item()) != (
                        ch,
                        eh,
                    ):
                        raise ValueError(f"Hash mismatch in {g1_path}")
                    two_cal = c3d["two_cal"].astype(np.float64)
                    two_eval = c3d["two_eval"].astype(np.float64)
                    ens_cal = c3d["ens_cal"].astype(np.float64)
                    ens_eval = c3d["ens_eval"].astype(np.float32)
                    g1_cal = g1d["cal"].astype(np.float64)
                    g1_eval = g1d["eval"].astype(np.float32)

                # Exp 17 rf_blend_fixed (25%) & rf_blend_by_pred (Val_Cal 0..0.5)
                rows.append(
                    score_prediction_idx(
                        model_name,
                        "rf_blend",
                        "rf_blend_fixed",
                        fold_name,
                        seed,
                        y_band_vals,
                        band_idx,
                        (two_eval + 0.25 * (rf_eval - two_eval)).astype(
                            np.float32
                        ),
                    )
                )
                grp_c = np.digitize(two_cal, [24, 48, 72, 168], right=True)
                grp_e = np.digitize(two_eval, [24, 48, 72, 168], right=True)

                def _choose_rf(mask: np.ndarray) -> float:
                    x = two_cal[mask]
                    y_m = y_cal[mask]
                    z = rf_cal[mask]
                    wm = w_cal[mask]
                    losses = [
                        np.dot(wm, np.abs(x + a * (z - x) - y_m)) for a in grid
                    ]
                    return float(grid[int(np.argmin(losses))])

                glob_a = _choose_rf(scoped)
                band_a = np.array([
                    _choose_rf(scoped & (grp_c == idx))
                    if (scoped & (grp_c == idx)).sum() >= 100
                    else glob_a
                    for idx in range(5)
                ])
                rows.append(
                    score_prediction_idx(
                        model_name,
                        "rf_blend",
                        "rf_blend_by_pred",
                        fold_name,
                        seed,
                        y_band_vals,
                        band_idx,
                        (two_eval + band_a[grp_e] * (rf_eval - two_eval)).astype(
                            np.float32
                        ),
                    )
                )

                # Exp 19: 5-source matrix [C3_mae_log, C3_short, C3_three, G1, RF]
                x_cal = np.column_stack((ens_cal, g1_cal, rf_cal))
                x_ev = np.column_stack(
                    (ens_eval, g1_eval, rf_eval.astype(np.float32))
                )
                valid = np.isfinite(y_cal) & np.isfinite(x_cal).all(axis=1)
                if not np.isfinite(y_eval).all() or not np.isfinite(x_ev).all():
                    raise ValueError(f"Non-finite eval inputs for {model_name}")

                rows.append(
                    score_prediction_idx(
                        model_name,
                        "linear_ensemble",
                        "eq_1+2+3+4+5",
                        fold_name,
                        seed,
                        y_band_vals,
                        band_idx,
                        np.maximum(x_ev.mean(axis=1), np.float32(0.0)),
                    )
                )
                for r_size in (2, 3, 4):
                    for combo in combinations(range(5), r_size):
                        tag = "eq_" + "+".join(str(i + 1) for i in combo)
                        pred = np.maximum(
                            x_ev[:, combo].mean(axis=1), np.float32(0.0)
                        )
                        rows.append(
                            score_prediction_idx(
                                model_name,
                                "linear_ensemble",
                                tag,
                                fold_name,
                                seed,
                                y_band_vals,
                                band_idx,
                                pred,
                            )
                        )

                for drop_idx in (-1, 0, 1, 2, 3, 4):
                    cols = np.flatnonzero(np.arange(5) != drop_idx)
                    tag = (
                        "ols_full"
                        if drop_idx == -1
                        else f"ols_drop_{drop_idx + 1}"
                    )
                    reg = LinearRegression().fit(
                        x_cal[valid][:, cols], y_cal[valid]
                    )
                    pred = np.maximum(
                        reg.predict(x_ev[:, cols]).astype(np.float32),
                        np.float32(0.0),
                    )
                    rows.append(
                        score_prediction_idx(
                            model_name,
                            "linear_ensemble",
                            tag,
                            fold_name,
                            seed,
                            y_band_vals,
                            band_idx,
                            pred,
                        )
                    )
                    ols_meta.append({
                        "model": model_name,
                        "fold": fold_name,
                        "seed": seed,
                        "candidate_tag": tag,
                        "val_rows": int(valid.sum()),
                        "intercept": float(reg.intercept_),
                        "coefficients": {
                            SOURCE_NAMES[c]: float(w)
                            for c, w in zip(cols, reg.coef_)
                        },
                    })

    out_df = pd.DataFrame(rows)
    out_csv = res_dir / "exp26_offline_rf_linear.csv"
    out_df.to_csv(out_csv, index=False)
    (res_dir / "exp26_offline_ols_weights.json").write_text(
        json.dumps(ols_meta, indent=2), encoding="utf8"
    )
    print(f"Wrote {out_csv} ({len(out_df)} rows) + OLS weights JSON.")


if __name__ == "__main__":
    run_offline()
