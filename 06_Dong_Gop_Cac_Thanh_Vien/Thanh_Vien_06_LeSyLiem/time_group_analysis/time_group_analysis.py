"""Phan tich chi tiet hieu nang mo hinh theo 3 nhom thoi gian (<= 168h).

Module nay phan ra tang LE_168h thanh 3 nhom nghiep vu hang hai:
- '<24h'   : y_true < 24.0 (Sieu ngan han / Can cang)
- '24-72h' : 24.0 <= y_true < 72.0 (Ngan han / Duyen hai)
- '72-168h': 72.0 <= y_true <= 168.0 (Trung han / Ngoai khoi)

Thiet ke chay tron ven tren Kaggle Notebook (hoac CLI):
- Che do 'runner1': Chay 4 thi nghiem dau + doi soat + ve bieu do.
- Che do 'runner2': Chay 4 thi nghiem cuoi + doi soat + ve bieu do
  (tu dong gop voi runner1 neu tim thay file CSV runner1 trong input).
- Che do 'both'   : Chay ca Nhóm cơ sở/M1-M3 & Nhóm M4-M8/Combined, tu dong gop CSV, doi soat
  khop N voi runner*_master_horizons.csv va ve tron bo bieu do DPI >= 300.
"""

# 1. Thu vien chuan
import argparse
import gc
import glob
from pathlib import Path
import re
import sys
from typing import Any
import zipfile

# 2. Thu vien ben thu ba
import numpy as np
import pandas as pd


LE168_LIMIT_HOURS = 168.0
ASYM_WEIGHT = 2.5

TIME_GROUP_SPECS: tuple[tuple[str, float | None, float, str], ...] = (
    ("<24h", None, 24.0, "lt"),
    ("24-72h", 24.0, 72.0, "lt"),
    ("72-168h", 72.0, 168.0, "le"),
)

TIME_GROUP_ORDER = [spec[0] for spec in TIME_GROUP_SPECS]

MODELS_ORDER = (
    "LightGBM",
    "XGBoost",
    "CatBoost",
    "Bi-LSTM",
    "PatchTST",
    "TFT",
    "ST-GNN",
)

SLUG_TO_EXP_VAR: dict[str, tuple[str, str]] = {
    # Nhóm cơ sở/M1-M3: Baseline, M1, M2, M3
    "00_baseline_b0": ("00_Baseline", "B0"),
    "m1_outlier_m1_a": ("M1_Outlier", "m1_a"),
    "m1_outlier_m1_b": ("M1_Outlier", "m1_b"),
    "m2_impute_v1_solo_goc": ("M2_Impute", "V1_Solo_Goc"),
    "m2_impute_v2_solo_noisuy": ("M2_Impute", "V2_Solo_NoiSuy"),
    "m2_impute_v3_solo_hinhhoc": ("M2_Impute", "V3_Solo_HinhHoc"),
    "m2_impute_v4_full_combined": ("M2_Impute", "V4_Full_Combined"),
    "m3_features_exp1_g1": ("M3_Features", "EXP1_G1"),
    "m3_features_exp2_g2": ("M3_Features", "EXP2_G2"),
    "m3_features_exp3_g3": ("M3_Features", "EXP3_G3"),
    "m3_features_exp4_g4": ("M3_Features", "EXP4_G4"),
    "m3_features_exp5_g5": ("M3_Features", "EXP5_G5"),
    "m3_features_exp6_all": ("M3_Features", "EXP6_ALL"),
    # Nhóm M4-M8/Combined: M4, M5, M6, M7
    "m4_rtma_rtma_32": ("M4_RTMA", "RTMA_32"),
    "m5_selection_s1_mi16_raw": ("M5_Selection", "S1_mi16_raw"),
    "m5_selection_s2_mi12_raw": ("M5_Selection", "S2_mi12_raw"),
    "m5_selection_st1_mi16_log1p": ("M5_Selection", "ST1_mi16_log1p"),
    "m5_selection_st2_mi12_log1p": ("M5_Selection", "ST2_mi12_log1p"),
    "m5_selection_t1_all20_log1p": ("M5_Selection", "T1_all20_log1p"),
    "m6_asymloss_a0.5": ("M6_AsymLoss", "A0.5"),
    "m6_asymloss_a2.0": ("M6_AsymLoss", "A2.0"),
    "m6_asymloss_v0c": ("M6_AsymLoss", "V0c"),
    "m6_asymloss_v1": ("M6_AsymLoss", "V1"),
    "m6_asymloss_v2": ("M6_AsymLoss", "V2"),
    "m6_asymloss_v3": ("M6_AsymLoss", "V3"),
    "m7_intervals_m7_adaptive": ("M7_Intervals", "M7_Adaptive"),
}

PRED_FILENAME_RE = re.compile(
    r"^pred_(.+)_(LightGBM|XGBoost|CatBoost|Bi-LSTM|PatchTST|TFT|ST-GNN)"
    r"_fold([123])\.(?:parquet|csv\.gz)$"
)


def resolve_pred_dir(pred_dir: str | Path, runner_tag: str = "") -> Path:
    """Xac dinh thu muc detailed_predictions hop le tu root Input hoac /kaggle/input."""
    cand = Path(pred_dir)
    if cand.is_dir() and any(cand.glob("eval_meta_fold*.parquet")):
        return cand

    for suffix in ("results/detailed_predictions", "detailed_predictions"):
        sub = cand / suffix
        if sub.is_dir() and any(sub.glob("eval_meta_fold*.parquet")):
            return sub

    kaggle_root = Path("/kaggle/input")
    if kaggle_root.is_dir():
        hits = sorted(
            {
                Path(p).parent
                for p in glob.glob(
                    "/kaggle/input/**/eval_meta_fold*.parquet",
                    recursive=True,
                )
            }
        )
        if len(hits) == 1:
            return hits[0]
        if len(hits) > 1:
            tag_l = runner_tag.lower()
            is_r2 = "2" in tag_l or "cu-i" in tag_l
            # Uu tien nhan dien bang noi dung file pred dac trung cua Nhóm cơ sở/M1-M3 vs Nhóm M4-M8/Combined
            marker_glob = "pred_m4_*.parquet" if is_r2 else "pred_00_baseline_b0_*.parquet"
            for hit in hits:
                if any(hit.glob(marker_glob)):
                    return hit
            hints = (
                ("4-th-nghi-m-cu-i", "runner2", "runner_song_song_2")
                if is_r2
                else ("4-th-nghi-m-u", "runner1", "runner_song_song_1")
            )
            for hit in hits:
                s_hit = str(hit).lower()
                if any(h in s_hit for h in hints):
                    return hit
            avail = "\n  - ".join(str(h) for h in hits)
            raise FileNotFoundError(
                "Tim thay nhieu thu muc detailed_predictions trong /kaggle/input. "
                f"Hay gan chinh xac duong dan:\n  - {avail}"
            )

    raise FileNotFoundError(
        f"Khong tim thay eval_meta_fold*.parquet tai '{pred_dir}'."
    )


def discover_master_horizons_csvs(
    pred_dir: Path, extra_paths: list[str | Path] | None = None
) -> list[Path]:
    """Tu dong tim runner*_master_horizons.csv hoac *_horizons.csv quanh pred_dir."""
    found: set[Path] = set()
    if extra_paths:
        for p in extra_paths:
            path_obj = Path(p)
            if path_obj.is_file():
                found.add(path_obj.resolve())

    for parent in (pred_dir.parent, pred_dir.parent.parent):
        if parent.is_dir():
            masters = list(parent.glob("*_master_horizons.csv"))
            target_list = masters if masters else list(parent.glob("*_horizons.csv"))
            for csv_p in target_list:
                found.add(csv_p.resolve())

    if Path("/kaggle/input").is_dir():
        for csv_s in glob.glob(
            "/kaggle/input/**/*_master_horizons.csv", recursive=True
        ):
            found.add(Path(csv_s).resolve())

    return sorted(found)


def parse_pred_filename(filename: str) -> tuple[str, str, str, str, str] | None:
    """Phan tich ten file pred_{exp_id}_{model}_fold{k}.parquet."""
    m = PRED_FILENAME_RE.match(filename)
    if not m:
        return None
    exp_id, model_name, fold_num = m.group(1), m.group(2), m.group(3)
    exp_name, var_name = SLUG_TO_EXP_VAR.get(exp_id, (exp_id, exp_id))
    return exp_id, exp_name, var_name, model_name, fold_num


def load_eval_meta(
    pred_dir: Path, fold_num: str
) -> tuple[np.ndarray, np.ndarray | None]:
    """Nap y_true va row_id tu eval_meta_fold{fold_num}.parquet."""
    meta_path = pred_dir / f"eval_meta_fold{fold_num}.parquet"
    if not meta_path.is_file():
        raise FileNotFoundError(f"Thieu file metadata: {meta_path}")

    df_meta = pd.read_parquet(meta_path)
    y_true = pd.to_numeric(df_meta["y_true"], errors="coerce").to_numpy(
        dtype=np.float64
    )
    row_ids = (
        pd.to_numeric(df_meta["row_id"], errors="coerce").to_numpy(
            dtype=np.int64
        )
        if "row_id" in df_meta.columns
        else None
    )
    return y_true, row_ids


def _read_pred_table(pred_path: Path) -> pd.DataFrame:
    """Doc file pred_*.parquet hoac pred_*.csv.gz."""
    if pred_path.name.endswith(".parquet"):
        return pd.read_parquet(pred_path)
    return pd.read_csv(pred_path)


def align_prediction_arrays(
    meta_y_true: np.ndarray,
    meta_row_ids: np.ndarray | None,
    pred_df: pd.DataFrame,
) -> tuple[np.ndarray, np.ndarray, np.ndarray | None, np.ndarray | None]:
    """Can chinh y_true va y_pred (them lower_90/upper_90 neu co)."""
    y_pred = pd.to_numeric(pred_df["y_pred"], errors="coerce").to_numpy(
        dtype=np.float64
    )
    lower = (
        pd.to_numeric(pred_df["lower_90"], errors="coerce").to_numpy(
            dtype=np.float64
        )
        if "lower_90" in pred_df.columns
        else None
    )
    upper = (
        pd.to_numeric(pred_df["upper_90"], errors="coerce").to_numpy(
            dtype=np.float64
        )
        if "upper_90" in pred_df.columns
        else None
    )

    if "row_id" not in pred_df.columns:
        if len(y_pred) != len(meta_y_true):
            raise ValueError(
                f"Lech so dong khong co row_id: pred={len(y_pred)} vs "
                f"meta={len(meta_y_true)}"
            )
        return meta_y_true, y_pred, lower, upper

    if meta_row_ids is None:
        raise ValueError("pred co row_id nhung eval_meta khong co row_id.")

    pred_rids = pd.to_numeric(pred_df["row_id"], errors="coerce").to_numpy(
        dtype=np.int64
    )
    is_contiguous = (
        len(meta_row_ids) > 0
        and meta_row_ids[0] == 0
        and meta_row_ids[-1] == len(meta_row_ids) - 1
        and np.array_equal(
            meta_row_ids, np.arange(len(meta_row_ids), dtype=np.int64)
        )
    )
    if is_contiguous and np.all(
        (pred_rids >= 0) & (pred_rids < len(meta_y_true))
    ):
        yt_matched = meta_y_true[pred_rids]
    else:
        lookup = pd.Series(meta_y_true, index=meta_row_ids)
        yt_matched = lookup.reindex(pred_rids).to_numpy(dtype=np.float64)

    return yt_matched, y_pred, lower, upper


def compute_group_metrics(
    yt: np.ndarray,
    yp: np.ndarray,
    total_all: int,
    total_le168: int,
    lower: np.ndarray | None = None,
    upper: np.ndarray | None = None,
) -> dict[str, Any]:
    """Tinh day du 14 chi so chuan Engine v2 cho mot nhom thoi gian."""
    n_sub = int(len(yt))
    if n_sub == 0:
        return {
            "N": 0,
            "Share_LE168_pct": 0.0,
            "Share_All_pct": 0.0,
            "MAE_hours": np.nan,
            "RMSE_hours": np.nan,
            "MedAE_hours": np.nan,
            "R2": np.nan,
            "MBE_bias_hours": np.nan,
            "Underprediction_pct": np.nan,
            "Overprediction_pct": np.nan,
            "Within_3h_pct": np.nan,
            "AsymCost_w2_5": np.nan,
            "PICP_90_pct": np.nan,
            "MPIW_hours": np.nan,
        }

    err = yp - yt
    abs_err = np.abs(err)
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((yt - np.mean(yt)) ** 2))
    r2_val = 1.0 - (ss_res / ss_tot) if ss_tot > 1e-12 else np.nan
    asym_25 = float(
        np.mean(np.where(err < 0.0, ASYM_WEIGHT, 1.0) * (err ** 2))
    )

    picp = np.nan
    mpiw = np.nan
    if lower is not None and upper is not None:
        covered = (yt >= lower) & (yt <= upper)
        picp = float(np.mean(covered) * 100.0)
        mpiw = float(np.mean(upper - lower))

    return {
        "N": n_sub,
        "Share_LE168_pct": float(100.0 * n_sub / max(total_le168, 1)),
        "Share_All_pct": float(100.0 * n_sub / max(total_all, 1)),
        "MAE_hours": float(np.mean(abs_err)),
        "RMSE_hours": float(np.sqrt(np.mean(err ** 2))),
        "MedAE_hours": float(np.median(abs_err)),
        "R2": float(r2_val) if np.isfinite(r2_val) else np.nan,
        "MBE_bias_hours": float(np.mean(err)),
        "Underprediction_pct": float(np.mean(err < 0.0) * 100.0),
        "Overprediction_pct": float(np.mean(err > 0.0) * 100.0),
        "Within_3h_pct": float(np.mean(abs_err <= 3.0) * 100.0),
        "AsymCost_w2_5": asym_25,
        "PICP_90_pct": picp,
        "MPIW_hours": mpiw,
    }


def _build_group_mask(
    yt_v: np.ndarray, low_bound: float | None, high_bound: float, op: str
) -> np.ndarray:
    """Tao mat na loc theo nguong [low_bound, high_bound) hoac <= high_bound."""
    mask = yt_v < high_bound if op == "lt" else yt_v <= high_bound
    if low_bound is not None:
        mask = mask & (yt_v >= low_bound)
    return mask


def evaluate_file_time_groups(
    runner_tag: str,
    exp_id: str,
    experiment: str,
    variant: str,
    model_name: str,
    fold_num: str,
    yt_raw: np.ndarray,
    yp_raw: np.ndarray,
    low_raw: np.ndarray | None,
    up_raw: np.ndarray | None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Phan ra du lieu thanh 3 nhom thoi gian va kiem tra khop tong LE_168h."""
    valid = np.isfinite(yt_raw) & np.isfinite(yp_raw)
    if low_raw is not None and up_raw is not None:
        valid = valid & np.isfinite(low_raw) & np.isfinite(up_raw)
        low_v = low_raw[valid]
        up_v = up_raw[valid]
    else:
        low_v = None
        up_v = None

    if not np.any(valid):
        raise ValueError(
            f"Khong co mau hop le cho {exp_id}/{model_name}/fold{fold_num}"
        )

    yt_v = yt_raw[valid]
    yp_v = yp_raw[valid]
    total_all = int(len(yt_v))
    total_le168 = int(np.sum(yt_v <= LE168_LIMIT_HOURS))
    fold_label = f"Fold_{fold_num}"

    rows: list[dict[str, Any]] = []
    sum_group_n = 0
    for grp_name, lo, hi, op in TIME_GROUP_SPECS:
        mask = _build_group_mask(yt_v, lo, hi, op)
        metrics = compute_group_metrics(
            yt=yt_v[mask],
            yp=yp_v[mask],
            total_all=total_all,
            total_le168=total_le168,
            lower=low_v[mask] if low_v is not None else None,
            upper=up_v[mask] if up_v is not None else None,
        )
        sum_group_n += int(metrics["N"])
        rows.append(
            {
                "Runner": runner_tag,
                "Experiment": experiment,
                "Variant": variant,
                "Exp_ID": exp_id,
                "Fold": fold_label,
                "Model": model_name,
                "Time_Group": grp_name,
                "All_Total_N": total_all,
                "LE168_Total_N": total_le168,
                **metrics,
            }
        )

    if sum_group_n != total_le168:
        raise AssertionError(
            f"Loi doi soat N tai {exp_id}/{model_name}/{fold_label}: "
            f"sum_3groups={sum_group_n} != LE168_N={total_le168}"
        )

    check_row = {
        "Runner": runner_tag,
        "Experiment": experiment,
        "Variant": variant,
        "Exp_ID": exp_id,
        "Fold": fold_label,
        "Model": model_name,
        "All_Total_N": total_all,
        "LE168_Total_N": total_le168,
        "Sum_3Groups_N": sum_group_n,
        "Exact_Match": sum_group_n == total_le168,
    }
    return rows, check_row


def summarize_by_fold(df_folds: pd.DataFrame) -> pd.DataFrame:
    """Tong hop trung binh va do lech chuan qua 3 Fold cho tung nhom thoi gian."""
    if df_folds.empty:
        return pd.DataFrame()

    group_cols = [
        "Runner",
        "Experiment",
        "Variant",
        "Exp_ID",
        "Model",
        "Time_Group",
    ]
    metric_cols = [
        "All_Total_N",
        "LE168_Total_N",
        "N",
        "Share_LE168_pct",
        "Share_All_pct",
        "MAE_hours",
        "RMSE_hours",
        "MedAE_hours",
        "R2",
        "MBE_bias_hours",
        "Underprediction_pct",
        "Overprediction_pct",
        "Within_3h_pct",
        "AsymCost_w2_5",
        "PICP_90_pct",
        "MPIW_hours",
    ]

    df_work = df_folds.copy()
    df_work["Time_Group"] = pd.Categorical(
        df_work["Time_Group"], categories=TIME_GROUP_ORDER, ordered=True
    )

    agg_dict: dict[str, list[str]] = {c: ["mean", "std"] for c in metric_cols}
    grouped = df_work.groupby(group_cols, observed=True, sort=False).agg(agg_dict)
    grouped.columns = [
        f"{col}_{stat}" if stat == "std" else col
        for col, stat in grouped.columns
    ]
    df_sum = grouped.reset_index()

    fold_counts = (
        df_work.groupby(group_cols, observed=True, sort=False)["Fold"]
        .nunique()
        .reset_index(name="Num_Folds")
    )
    df_sum = df_sum.merge(fold_counts, on=group_cols, how="left")
    df_sum["Time_Group"] = df_sum["Time_Group"].astype(str)
    return df_sum


def cross_check_against_master_horizons(
    df_folds: pd.DataFrame,
    horizons_csvs: list[Path],
) -> pd.DataFrame:
    """Doi soat tong N cua 3 nhom voi LE_168h N trong runner*_horizons.csv."""
    ref_frames = []
    for p in horizons_csvs:
        if p.is_file():
            df_h = pd.read_csv(p)
            if "Horizon" not in df_h.columns:
                continue
            df_h = df_h[df_h["Horizon"] == "LE_168h"][
                ["Experiment", "Variant", "Fold", "Model", "N"]
            ].rename(columns={"N": "Master_LE168_N"})
            ref_frames.append(df_h)

    if not ref_frames:
        return pd.DataFrame()

    df_ref = pd.concat(ref_frames, ignore_index=True).drop_duplicates(
        subset=["Experiment", "Variant", "Fold", "Model"]
    )
    df_sum_n = (
        df_folds.groupby(["Experiment", "Variant", "Fold", "Model"], as_index=False)[
            "N"
        ]
        .sum()
        .rename(columns={"N": "Sum_3Groups_N"})
    )
    df_cmp = df_sum_n.merge(
        df_ref, on=["Experiment", "Variant", "Fold", "Model"], how="inner"
    )
    df_cmp["Diff_N"] = df_cmp["Sum_3Groups_N"] - df_cmp["Master_LE168_N"]
    df_cmp["Matched_Master"] = df_cmp["Diff_N"] == 0
    return df_cmp


def generate_time_group_charts(
    df_summary: pd.DataFrame, chart_dir: Path, prefix: str = ""
) -> list[Path]:
    """Ve bo bieu do chuan DPI >= 300 cho phan tich 3 nhom thoi gian."""
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "[WARN] May hien khong co matplotlib; bo qua buoc ve bieu do."
        )
        return []

    chart_dir.mkdir(parents=True, exist_ok=True)
    saved_paths: list[Path] = []
    plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.3})
    p_tag = f"{prefix}_" if prefix else ""

    # Bieu do 1: So sanh MAE va Underprediction_pct cua 7 mo hinh tai Baseline B0
    df_b0 = df_summary[df_summary["Exp_ID"] == "00_baseline_b0"].copy()
    if not df_b0.empty:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), dpi=300)
        models = [m for m in MODELS_ORDER if m in df_b0["Model"].unique()]
        x = np.arange(len(models))
        width = 0.25
        colors = ("#1f77b4", "#ff7f0e", "#2ca02c")

        for idx, grp in enumerate(TIME_GROUP_ORDER):
            sub = (
                df_b0[df_b0["Time_Group"] == grp]
                .set_index("Model")
                .reindex(models)
            )
            axes[0].bar(
                x + (idx - 1) * width,
                sub["MAE_hours"],
                width,
                label=grp,
                color=colors[idx],
            )
            axes[1].bar(
                x + (idx - 1) * width,
                sub["Underprediction_pct"],
                width,
                label=grp,
                color=colors[idx],
            )

        axes[0].set_title("Baseline B0: MAE theo 3 Nhom Thoi gian (<= 168h)")
        axes[0].set_ylabel("MAE (gio)")
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(models, rotation=20)
        axes[0].legend(title="Nhom thoi gian")

        axes[1].set_title("Baseline B0: Ty le Du bao som (%) theo 3 Nhom")
        axes[1].set_ylabel("Underprediction_pct (%)")
        axes[1].set_xticks(x)
        axes[1].set_xticklabels(models, rotation=20)
        axes[1].legend(title="Nhom thoi gian")

        fig.tight_layout()
        p1 = chart_dir / f"fig_{p_tag}baseline_b0_7models.png"
        fig.savefig(p1, dpi=300, bbox_inches="tight")
        plt.close(fig)
        saved_paths.append(p1)

    # Bieu do 2: Doi chung cac Module tieu bieu (tuong ung cac bien the co trong df_summary)
    key_exps = [
        ("00_baseline_b0", "B0 (Baseline)"),
        ("m1_outlier_m1_a", "M1 (m1_a)"),
        ("m2_impute_v4_full_combined", "M2 (V4_Full)"),
        ("m3_features_exp1_g1", "M3 (EXP1_G1)"),
        ("m3_features_exp6_all", "M3 (EXP6_ALL)"),
        ("m4_rtma_rtma_32", "M4 (RTMA_32)"),
        ("m5_selection_st2_mi12_log1p", "M5 (ST2_log1p)"),
        ("m5_selection_t1_all20_log1p", "M5 (T1_log1p)"),
        ("m6_asymloss_v2", "M6 (V2 w=2.5)"),
        ("m6_asymloss_v3", "M6 (V3 w=3.5)"),
    ]
    avail_exps = [
        (eid, lbl) for eid, lbl in key_exps if eid in df_summary["Exp_ID"].unique()
    ]
    if len(avail_exps) >= 2:
        target_model = "XGBoost"
        sub_m = df_summary[
            (df_summary["Model"] == target_model)
            & (df_summary["Exp_ID"].isin([e[0] for e in avail_exps]))
        ].copy()
        if not sub_m.empty:
            fig, ax = plt.subplots(figsize=(13, 5.5), dpi=300)
            x = np.arange(len(avail_exps))
            width = 0.25
            colors = ("#1f77b4", "#ff7f0e", "#2ca02c")
            for idx, grp in enumerate(TIME_GROUP_ORDER):
                vals = []
                for eid, _ in avail_exps:
                    row = sub_m[
                        (sub_m["Exp_ID"] == eid) & (sub_m["Time_Group"] == grp)
                    ]
                    vals.append(
                        float(row["MAE_hours"].iloc[0]) if not row.empty else np.nan
                    )
                ax.bar(
                    x + (idx - 1) * width,
                    vals,
                    width,
                    label=grp,
                    color=colors[idx],
                )
            ax.set_title(
                f"Ablation theo 3 Nhom Thoi gian tren {target_model} (Mean 3 Folds)"
            )
            ax.set_ylabel("MAE (gio)")
            ax.set_xticks(x)
            ax.set_xticklabels([lbl for _, lbl in avail_exps], rotation=20)
            ax.legend(title="Nhom thoi gian")
            fig.tight_layout()
            p2 = chart_dir / f"fig_{p_tag}ablation_xgboost.png"
            fig.savefig(p2, dpi=300, bbox_inches="tight")
            plt.close(fig)
            saved_paths.append(p2)

    # Bieu do 3: Khoang tin cay M7_Adaptive theo 3 nhom
    df_m7 = df_summary[
        (df_summary["Exp_ID"] == "m7_intervals_m7_adaptive")
        & df_summary["PICP_90_pct"].notna()
    ].copy()
    if not df_m7.empty:
        fig, axes = plt.subplots(1, 2, figsize=(13, 5.2), dpi=300)
        models = [m for m in MODELS_ORDER if m in df_m7["Model"].unique()]
        x = np.arange(len(models))
        width = 0.25
        colors = ("#1f77b4", "#ff7f0e", "#2ca02c")
        for idx, grp in enumerate(TIME_GROUP_ORDER):
            s_g = (
                df_m7[df_m7["Time_Group"] == grp]
                .set_index("Model")
                .reindex(models)
            )
            axes[0].bar(
                x + (idx - 1) * width,
                s_g["PICP_90_pct"],
                width,
                label=grp,
                color=colors[idx],
            )
            axes[1].bar(
                x + (idx - 1) * width,
                s_g["MPIW_hours"],
                width,
                label=grp,
                color=colors[idx],
            )
        axes[0].axhline(
            90.0, color="red", linestyle="--", linewidth=1.0, label="Muc tieu 90%"
        )
        axes[0].set_title("M7 Adaptive: Do phu PICP_90 (%) theo 3 Nhom")
        axes[0].set_ylabel("PICP_90_pct (%)")
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(models, rotation=20)
        axes[0].legend()

        axes[1].set_title("M7 Adaptive: Do rong MPIW (gio) theo 3 Nhom")
        axes[1].set_ylabel("MPIW (gio)")
        axes[1].set_xticks(x)
        axes[1].set_xticklabels(models, rotation=20)
        axes[1].legend()

        fig.tight_layout()
        p3 = chart_dir / f"fig_{p_tag}m7_intervals.png"
        fig.savefig(p3, dpi=300, bbox_inches="tight")
        plt.close(fig)
        saved_paths.append(p3)

    return saved_paths


def run_time_group_analysis(
    pred_dir: str | Path,
    runner_tag: str,
    output_dir: str | Path,
    target_experiments: list[str] | None = None,
    target_models: list[str] | None = None,
    master_horizons_csvs: list[str | Path] | None = None,
    make_charts: bool = True,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Chay phan tich 3 nhom thoi gian tren detailed_predictions cua mot Runner."""
    resolved_dir = resolve_pred_dir(pred_dir, runner_tag=runner_tag)
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    print(f"[INFO] Runner={runner_tag} | Reading from: {resolved_dir}")

    files_by_fold: dict[str, list[tuple[str, str, str, str, Path]]] = {
        "1": [],
        "2": [],
        "3": [],
    }
    target_exp_set = (
        {e.lower() for e in target_experiments} if target_experiments else None
    )
    target_mod_set = set(target_models) if target_models else None

    for p_file in sorted(resolved_dir.iterdir()):
        if not p_file.is_file():
            continue
        parsed = parse_pred_filename(p_file.name)
        if parsed is None:
            continue
        exp_id, exp_name, var_name, model_name, fold_num = parsed
        if target_exp_set is not None and exp_id.lower() not in target_exp_set:
            continue
        if target_mod_set is not None and model_name not in target_mod_set:
            continue
        files_by_fold[fold_num].append(
            (exp_id, exp_name, var_name, model_name, p_file)
        )

    total_files = sum(len(v) for v in files_by_fold.values())
    if total_files == 0:
        raise FileNotFoundError(
            f"Khong tim thay file pred_*.parquet phu hop trong {resolved_dir}"
        )
    print(f"[INFO] Tong so file pred can xu ly: {total_files}")

    all_rows: list[dict[str, Any]] = []
    check_rows: list[dict[str, Any]] = []
    processed = 0

    for fold_num in ("1", "2", "3"):
        fold_items = files_by_fold[fold_num]
        if not fold_items:
            continue
        meta_yt, meta_rids = load_eval_meta(resolved_dir, fold_num)
        print(
            f"[FOLD {fold_num}] Da nap eval_meta ({len(meta_yt):,} dong), "
            f"xu ly {len(fold_items)} file pred..."
        )

        for exp_id, exp_name, var_name, model_name, p_file in fold_items:
            pred_df = _read_pred_table(p_file)
            yt_m, yp_m, low_m, up_m = align_prediction_arrays(
                meta_yt, meta_rids, pred_df
            )
            f_rows, c_row = evaluate_file_time_groups(
                runner_tag=runner_tag,
                exp_id=exp_id,
                experiment=exp_name,
                variant=var_name,
                model_name=model_name,
                fold_num=fold_num,
                yt_raw=yt_m,
                yp_raw=yp_m,
                low_raw=low_m,
                up_raw=up_m,
            )
            all_rows.extend(f_rows)
            check_rows.append(c_row)
            processed += 1
            if processed % 35 == 0 or processed == total_files:
                print(
                    f"  -> Tien do: {processed}/{total_files} files "
                    f"({100.0 * processed / total_files:.1f}%)"
                )

        del meta_yt, meta_rids
        gc.collect()

    df_folds = pd.DataFrame(all_rows)
    df_checks = pd.DataFrame(check_rows)
    df_summary = summarize_by_fold(df_folds)

    f_by_fold = out_path / f"time_group_{runner_tag}_by_fold.csv"
    f_summary = out_path / f"time_group_{runner_tag}_summary.csv"
    f_checks = out_path / f"time_group_{runner_tag}_sanity_checks.csv"

    df_folds.to_csv(f_by_fold, index=False)
    df_summary.to_csv(f_summary, index=False)
    df_checks.to_csv(f_checks, index=False)

    created_files = [f_by_fold, f_summary, f_checks]

    # Tu dong doi soat chéo voi master_horizons.csv ngay tren Kaggle neu co
    horizons = discover_master_horizons_csvs(resolved_dir, master_horizons_csvs)
    if horizons:
        df_cmp = cross_check_against_master_horizons(df_folds, horizons)
        if not df_cmp.empty:
            f_cmp = out_path / f"time_group_{runner_tag}_master_crosscheck.csv"
            df_cmp.to_csv(f_cmp, index=False)
            created_files.append(f_cmp)
            n_ok = int(df_cmp["Matched_Master"].sum())
            print(
                f"[CROSS-CHECK] Khop LE_168h Master: {n_ok}/{len(df_cmp)} dong "
                f"({f_cmp.name})"
            )

    if make_charts:
        charts = generate_time_group_charts(
            df_summary, out_path / f"charts_{runner_tag}", prefix=runner_tag
        )
        created_files.extend(charts)

    print(f"[DONE] Da luu {len(created_files)} tep trong {out_path}")
    return df_folds, df_summary, df_checks


def merge_and_verify_runners(
    r1_fold_csv: str | Path,
    r2_fold_csv: str | Path,
    output_dir: str | Path,
    master_horizons_csvs: list[str | Path] | None = None,
    make_charts: bool = True,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Gop CSV Nhóm cơ sở/M1-M3 + Nhóm M4-M8/Combined, doi soat voi master_horizons va ve bieu do."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    frames = [pd.read_csv(p) for p in (r1_fold_csv, r2_fold_csv) if Path(p).is_file()]
    if not frames:
        raise FileNotFoundError("Khong tim thay file CSV fold nao de gop.")

    df_folds = pd.concat(frames, ignore_index=True)
    df_summary = summarize_by_fold(df_folds)

    f_folds = out_path / "time_group_metrics_by_fold.csv"
    f_summary = out_path / "time_group_metrics_summary.csv"
    df_folds.to_csv(f_folds, index=False)
    df_summary.to_csv(f_summary, index=False)
    print(
        f"[MERGED] Da xuat:\n  - {f_folds} ({len(df_folds)} dong)"
        f"\n  - {f_summary} ({len(df_summary)} dong)"
    )

    horizons = discover_master_horizons_csvs(out_path, master_horizons_csvs)
    if horizons:
        df_cmp = cross_check_against_master_horizons(df_folds, horizons)
        if not df_cmp.empty:
            f_cmp = out_path / "time_group_master_crosscheck.csv"
            df_cmp.to_csv(f_cmp, index=False)
            n_total = len(df_cmp)
            n_ok = int(df_cmp["Matched_Master"].sum())
            print(
                f"[CROSS-CHECK] Khop LE_168h Master: {n_ok}/{n_total} dong "
                f"(file: {f_cmp})"
            )

    if make_charts:
        charts = generate_time_group_charts(df_summary, out_path / "charts")
        for c in charts:
            print(f"[CHART] {c}")

    return df_folds, df_summary


def package_outputs_zip(output_dir: str | Path, zip_name: str) -> Path:
    """Nen tat ca CSV va PNG ket qua thanh 1 file zip de tai nhanh tu Kaggle."""
    out_path = Path(output_dir)
    zip_path = out_path / zip_name
    files_to_zip = sorted(
        list(out_path.glob("time_group_*.csv"))
        + list(out_path.glob("charts*/*.png"))
    )
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in files_to_zip:
            zf.write(f, arcname=f.relative_to(out_path))
    print(f"[ZIP] Da dong goi {len(files_to_zip)} tep vao {zip_path}")
    return zip_path


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Phan tich tham so dong lenh cho che do analyze hoac merge."""
    parser = argparse.ArgumentParser(
        description="Phan tich 3 nhom thoi gian (<24h, 24-72h, 72-168h) DS317."
    )
    parser.add_argument(
        "--mode",
        choices=("analyze", "merge"),
        default="analyze",
        help="analyze: chay tren detailed_predictions; merge: gop R1 + R2 CSV.",
    )
    parser.add_argument("--pred-dir", type=Path, help="Thu muc detailed_predictions.")
    parser.add_argument(
        "--runner-tag",
        default="runner1",
        help="Nhan runner ('runner1' hoac 'runner2').",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("."),
        help="Thu muc luu ket qua dau ra.",
    )
    parser.add_argument(
        "--experiments",
        nargs="+",
        default=None,
        help="Danh sach exp_id tuy chon (mac dinh: tat ca).",
    )
    parser.add_argument("--r1-csv", type=Path, help="File by_fold CSV Nhóm cơ sở/M1-M3.")
    parser.add_argument("--r2-csv", type=Path, help="File by_fold CSV Nhóm M4-M8/Combined.")
    parser.add_argument(
        "--horizons-csvs",
        nargs="+",
        default=None,
        help="Cac file runner*_master_horizons.csv de doi soat N.",
    )
    return parser.parse_args(argv)


def main() -> int:
    """Diem vao dong lenh."""
    args = parse_args(sys.argv[1:])
    if args.mode == "analyze":
        if not args.pred_dir:
            raise ValueError("Can truyen --pred-dir cho che do analyze.")
        run_time_group_analysis(
            pred_dir=args.pred_dir,
            runner_tag=args.runner_tag,
            output_dir=args.output_dir,
            target_experiments=args.experiments,
        )
    else:
        if not args.r1_csv or not args.r2_csv:
            raise ValueError("Can truyen --r1-csv va --r2-csv cho che do merge.")
        merge_and_verify_runners(
            r1_fold_csv=args.r1_csv,
            r2_fold_csv=args.r2_csv,
            output_dir=args.output_dir,
            master_horizons_csvs=args.horizons_csvs,
            make_charts=True,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
