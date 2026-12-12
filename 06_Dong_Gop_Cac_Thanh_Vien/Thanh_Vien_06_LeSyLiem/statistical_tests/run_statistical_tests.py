"""Kiem dinh thong ke Wilcoxon, Diebold-Mariano va Paired Bootstrap (2,000 lan).

Module nay tai su dung truc tiep cac ham trong
``kiem_dinh_thong_ke_wilcoxon_dm.py`` (``compute_loss_series``,
``wilcoxon_signed_rank_test``, ``diebold_mariano_test``), bo sung
``paired_bootstrap_test`` toi uu bo nho (Partition-Sum Bootstrap bao toan
100% phuong sai tren tap du lieu lon ~3.55 trieu dong/Fold) va chay tren
ca 6 phan tang: ``All``, ``LE_168h``, ``GT_168h``, ``<24h``, ``24-72h``,
``72-168h``.

Ho tro ghep cap doc lap giua 2 thu muc Nhóm cơ sở/M1-M3 (``00_baseline_b0``..M3)
va Nhóm M4-M8/Combined (M4..M7), dong thoi ho tro kiem dinh do rong khoang du bao
``MPIW_width`` giua ``m7_intervals_m7_adaptive`` va ``00_baseline_b0``.
"""

# 1. Thu vien chuan
import argparse
import gc
import glob
import importlib.util
from pathlib import Path
import sys
import time
from typing import Any

# 2. Thu vien ben thu ba
import numpy as np
import pandas as pd


STRATA_ORDER = ("All", "LE_168h", "GT_168h", "<24h", "24-72h", "72-168h")
MODELS_ORDER = (
    "LightGBM",
    "XGBoost",
    "CatBoost",
    "Bi-LSTM",
    "PatchTST",
    "TFT",
    "ST-GNN",
)
FOLDS_ORDER = ("1", "2", "3")
LE168_LIMIT_HOURS = 168.0
DEFAULT_N_BOOT = 2000
DEFAULT_WILCOXON_MAX = 200_000
DEFAULT_SEED = 42
DEFAULT_ASYM_WEIGHT = 2.5

# Danh sach cap doi sanh mac dinh:
# (pair_id, base_runner, base_exp, cand_runner, cand_exp, metric_modes)
# metric_modes gom "abs" (MAE), "asym" (AsymCost w=2.5), "mpiw" (do rong PI90)
DEFAULT_COMPARISON_SPECS: tuple[
    tuple[str, str, str, str, str, tuple[str, ...]], ...
] = (
    ("B0_vs_M1a", "runner1", "00_baseline_b0", "runner1", "m1_outlier_m1_a", ("abs",)),
    ("B0_vs_M1b", "runner1", "00_baseline_b0", "runner1", "m1_outlier_m1_b", ("abs",)),
    ("B0_vs_M2_V4", "runner1", "00_baseline_b0", "runner1", "m2_impute_v4_full_combined", ("abs",)),
    ("B0_vs_M3_G1", "runner1", "00_baseline_b0", "runner1", "m3_features_exp1_g1", ("abs",)),
    ("B0_vs_M3_ALL", "runner1", "00_baseline_b0", "runner1", "m3_features_exp6_all", ("abs",)),
    ("B0_vs_M4_RTMA", "runner1", "00_baseline_b0", "runner2", "m4_rtma_rtma_32", ("abs",)),
    ("B0_vs_M5_ST1", "runner1", "00_baseline_b0", "runner2", "m5_selection_st1_mi16_log1p", ("abs",)),
    ("B0_vs_M5_ST2", "runner1", "00_baseline_b0", "runner2", "m5_selection_st2_mi12_log1p", ("abs",)),
    ("B0_vs_M5_T1", "runner1", "00_baseline_b0", "runner2", "m5_selection_t1_all20_log1p", ("abs",)),
    ("B0_vs_M6_V1", "runner1", "00_baseline_b0", "runner2", "m6_asymloss_v1", ("abs", "asym")),
    ("B0_vs_M6_V2", "runner1", "00_baseline_b0", "runner2", "m6_asymloss_v2", ("abs", "asym")),
    ("B0_vs_M6_V3", "runner1", "00_baseline_b0", "runner2", "m6_asymloss_v3", ("abs", "asym")),
    ("M4_vs_M5_T1", "runner2", "m4_rtma_rtma_32", "runner2", "m5_selection_t1_all20_log1p", ("abs",)),
    ("M5_T1_vs_M6_V3", "runner2", "m5_selection_t1_all20_log1p", "runner2", "m6_asymloss_v3", ("asym",)),
    ("B0_vs_M7_MPIW", "runner1", "00_baseline_b0", "runner2", "m7_intervals_m7_adaptive", ("mpiw",)),
)


def load_stat_module(stat_module_path: str | Path | None = None) -> Any:
    """Nap dong module kiem_dinh_thong_ke_wilcoxon_dm.py hien co trong repo."""
    candidates: list[Path] = []
    if stat_module_path is not None:
        candidates.append(Path(stat_module_path))

    here = Path(__file__).resolve()
    candidates.append(here.parent / "kiem_dinh_thong_ke_wilcoxon_dm.py")
    candidates.append(Path.cwd() / "kiem_dinh_thong_ke_wilcoxon_dm.py")

    for parent in (here.parent, here.parent.parent, here.parent.parent.parent):
        candidates.append(
            parent
            / "DS317_R11_Nhom03_HoSoNopDoAn"
            / "03_SourceCode"
            / "kiem_dinh_thong_ke_wilcoxon_dm.py"
        )

    target = next((c for c in candidates if c.is_file()), None)
    if target is None:
        tried = ", ".join(str(c) for c in candidates)
        raise FileNotFoundError(
            f"Khong tim thay kiem_dinh_thong_ke_wilcoxon_dm.py. Da thu: {tried}"
        )

    spec = importlib.util.spec_from_file_location("kiem_dinh_stat_mod", target)
    if spec is None or spec.loader is None:
        raise ImportError(f"Khong the tao spec import tu: {target}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def resolve_runner_pred_dir(pred_dir: str | Path, runner_tag: str) -> Path:
    """Xac dinh thu muc detailed_predictions cho runner1 hoac runner2."""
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
        is_r2 = "2" in runner_tag.lower() or "cu-i" in runner_tag.lower()
        marker = "pred_m4_*.parquet" if is_r2 else "pred_00_baseline_b0_*.parquet"
        for hit in hits:
            if any(hit.glob(marker)):
                return hit
        hints = (
            ("4-th-nghi-m-cu-i", "runner2", "runner_song_song_2")
            if is_r2
            else ("4-th-nghi-m-u", "runner1", "runner_song_song_1")
        )
        for hit in hits:
            if any(h in str(hit).lower() for h in hints):
                return hit

    raise FileNotFoundError(
        f"Khong tim thay eval_meta_fold*.parquet cho {runner_tag} tai '{pred_dir}'."
    )


def find_pred_file(pred_dir: Path, exp_id: str, model: str, fold_num: str) -> Path:
    """Tim file pred_{exp_id}_{model}_fold{fold_num}.parquet hoac .csv.gz."""
    for ext in (".parquet", ".csv.gz"):
        p = pred_dir / f"pred_{exp_id}_{model}_fold{fold_num}{ext}"
        if p.is_file():
            return p
    raise FileNotFoundError(
        f"Thieu file pred cho ({exp_id}, {model}, fold{fold_num}) trong {pred_dir}"
    )


def load_eval_meta(pred_dir: Path, fold_num: str) -> tuple[np.ndarray, np.ndarray | None]:
    """Nap cot y_true va row_id tu eval_meta_fold{fold_num}.parquet."""
    meta_path = pred_dir / f"eval_meta_fold{fold_num}.parquet"
    if not meta_path.is_file():
        raise FileNotFoundError(f"Thieu metadata fold {fold_num}: {meta_path}")
    df_meta = pd.read_parquet(meta_path)
    y_true = pd.to_numeric(df_meta["y_true"], errors="coerce").to_numpy(dtype=np.float64)
    row_ids = (
        pd.to_numeric(df_meta["row_id"], errors="coerce").to_numpy(dtype=np.int64)
        if "row_id" in df_meta.columns
        else None
    )
    return y_true, row_ids


def _read_table(path: Path, columns: list[str] | None = None) -> pd.DataFrame:
    """Doc file parquet hoac csv.gz, toi uu chi doc cot can thiet."""
    if path.name.endswith(".parquet"):
        if columns is None:
            return pd.read_parquet(path)
        try:
            import pyarrow.parquet as pq  # type: ignore

            schema_names = set(pq.read_schema(path).names)
            cols_avail = [c for c in columns if c in schema_names]
            return pd.read_parquet(path, columns=cols_avail)
        except Exception:
            return pd.read_parquet(path)
    return pd.read_csv(path)


def _extract_aligned_to_meta(
    pred_df: pd.DataFrame,
    meta_len: int,
    meta_row_ids: np.ndarray | None,
    need_intervals: bool,
) -> tuple[np.ndarray, np.ndarray, np.ndarray | None, np.ndarray | None]:
    """Trich xuat (row_ids, y_pred, lower_90, upper_90) theo quy chuan row_id."""
    y_pred = pd.to_numeric(pred_df["y_pred"], errors="coerce").to_numpy(dtype=np.float64)
    lower = (
        pd.to_numeric(pred_df["lower_90"], errors="coerce").to_numpy(dtype=np.float64)
        if need_intervals and "lower_90" in pred_df.columns
        else None
    )
    upper = (
        pd.to_numeric(pred_df["upper_90"], errors="coerce").to_numpy(dtype=np.float64)
        if need_intervals and "upper_90" in pred_df.columns
        else None
    )

    if "row_id" in pred_df.columns:
        rids = pd.to_numeric(pred_df["row_id"], errors="coerce").to_numpy(dtype=np.int64)
        return rids, y_pred, lower, upper

    if len(y_pred) != meta_len:
        raise ValueError(
            f"Lech chieu dai khong co row_id: pred={len(y_pred)} vs meta={meta_len}"
        )
    if meta_row_ids is None:
        rids = np.arange(meta_len, dtype=np.int64)
    else:
        rids = meta_row_ids
    return rids, y_pred, lower, upper


def align_pair_data(
    base_meta: tuple[np.ndarray, np.ndarray | None],
    cand_meta: tuple[np.ndarray, np.ndarray | None],
    base_df: pd.DataFrame,
    cand_df: pd.DataFrame,
    need_intervals: bool = False,
) -> dict[str, np.ndarray | None]:
    """Can chinh cap (baseline, candidate) tren cung tap row_id hop le.

    Ho tro ca truong hop baseline va candidate nam o 2 Runner khac nhau
    hoac candidate (nhu M1) chi du bao tren tap con row_id.
    """
    yt_base_meta, rids_base_meta = base_meta
    yt_cand_meta, rids_cand_meta = cand_meta

    b_rids, b_pred, b_low, b_up = _extract_aligned_to_meta(
        base_df, len(yt_base_meta), rids_base_meta, need_intervals
    )
    c_rids, c_pred, c_low, c_up = _extract_aligned_to_meta(
        cand_df, len(yt_cand_meta), rids_cand_meta, need_intervals
    )

    def _lookup_y_true(
        rids: np.ndarray, yt_meta: np.ndarray, rids_meta: np.ndarray | None
    ) -> np.ndarray:
        if rids_meta is None:
            return yt_meta[rids]
        is_seq = (
            len(rids_meta) > 0
            and rids_meta[0] == 0
            and rids_meta[-1] == len(rids_meta) - 1
            and np.array_equal(rids_meta, np.arange(len(rids_meta), dtype=np.int64))
        )
        if is_seq and np.all((rids >= 0) & (rids < len(yt_meta))):
            return yt_meta[rids]
        s = pd.Series(yt_meta, index=rids_meta)
        return s.reindex(rids).to_numpy(dtype=np.float64)

    # Nhanh nhanh: cung row_id theo dung thu tu (pho bien cho 95% thi nghiem)
    if len(b_rids) == len(c_rids) and np.array_equal(b_rids, c_rids):
        y_true = _lookup_y_true(b_rids, yt_base_meta, rids_base_meta)
        y_true_c = _lookup_y_true(c_rids, yt_cand_meta, rids_cand_meta)
        if not np.allclose(y_true, y_true_c, equal_nan=True):
            raise ValueError("Lech y_true giua eval_meta cua baseline va candidate.")
        mask = np.isfinite(y_true) & np.isfinite(b_pred) & np.isfinite(c_pred)
        if need_intervals and (b_low is None or b_up is None or c_low is None or c_up is None):
            raise ValueError("Thieu lower_90/upper_90 khi kiem dinh MPIW.")
        if need_intervals:
            assert b_low is not None and b_up is not None and c_low is not None and c_up is not None
            mask &= np.isfinite(b_low) & np.isfinite(b_up) & np.isfinite(c_low) & np.isfinite(c_up)
        return {
            "y_true": y_true[mask],
            "y_pred_base": b_pred[mask],
            "y_pred_cand": c_pred[mask],
            "width_base": (b_up[mask] - b_low[mask]) if need_intervals and b_up is not None and b_low is not None else None,
            "width_cand": (c_up[mask] - c_low[mask]) if need_intervals and c_up is not None and c_low is not None else None,
        }

    # Truong hop M1 loc outlier hoac thu tu row_id khac nhau: giao row_id
    common_rids, idx_b, idx_c = np.intersect1d(
        b_rids, c_rids, assume_unique=False, return_indices=True
    )
    if len(common_rids) == 0:
        raise ValueError("Khong co row_id chung giua baseline va candidate.")

    y_true = _lookup_y_true(common_rids, yt_base_meta, rids_base_meta)
    y_true_c = _lookup_y_true(common_rids, yt_cand_meta, rids_cand_meta)
    if not np.allclose(y_true, y_true_c, equal_nan=True):
        raise ValueError("Lech y_true sau khi giao row_id.")

    bp = b_pred[idx_b]
    cp = c_pred[idx_c]
    mask = np.isfinite(y_true) & np.isfinite(bp) & np.isfinite(cp)
    wb = wc = None
    if need_intervals:
        if b_low is None or b_up is None or c_low is None or c_up is None:
            raise ValueError("Thieu lower_90/upper_90 khi kiem dinh MPIW.")
        wb_raw = b_up[idx_b] - b_low[idx_b]
        wc_raw = c_up[idx_c] - c_low[idx_c]
        mask &= np.isfinite(wb_raw) & np.isfinite(wc_raw)
        wb = wb_raw[mask]
        wc = wc_raw[mask]

    return {
        "y_true": y_true[mask],
        "y_pred_base": bp[mask],
        "y_pred_cand": cp[mask],
        "width_base": wb,
        "width_cand": wc,
    }


def build_stratum_masks(y_true: np.ndarray) -> dict[str, np.ndarray]:
    """Tao 6 mat na phan tang dong bo theo thoi gian con lai."""
    return {
        "All": np.ones(len(y_true), dtype=bool),
        "LE_168h": y_true <= LE168_LIMIT_HOURS,
        "GT_168h": y_true > LE168_LIMIT_HOURS,
        "<24h": y_true < 24.0,
        "24-72h": (y_true >= 24.0) & (y_true < 72.0),
        "72-168h": (y_true >= 72.0) & (y_true <= LE168_LIMIT_HOURS),
    }


def paired_bootstrap_test(
    diff: np.ndarray,
    n_boot: int = DEFAULT_N_BOOT,
    seed: int = DEFAULT_SEED,
    n_buckets: int = 10_000,
    exact_threshold: int = 50_000,
) -> dict[str, float]:
    """Kiem dinh Paired Bootstrap hai phia tren chuoi hieu mat mat diff = L_c - L_b.

    - Khi N <= exact_threshold: lay mau lap truc tiep tung phan tu.
    - Khi N > exact_threshold: dung Partition-Sum Bootstrap voi n_buckets nhom
      ngau nhien (su dung np.bincount giu nguyen 100% so dong N va phuong sai 1/N).
    - Gia tri p-value duoc tinh theo centered bootstrap null (Davison & Hinkley 1997)
      voi lam tron Laplace (count + 1) / (n_boot + 1).
    """
    d = np.asarray(diff, dtype=np.float64)
    n = len(d)
    if n < 2:
        return {
            "n_obs": float(n),
            "obs_mean_diff": float(np.mean(d)) if n == 1 else np.nan,
            "boot_mean_diff": np.nan,
            "boot_se": np.nan,
            "boot_ci_low": np.nan,
            "boot_ci_high": np.nan,
            "boot_p_value": np.nan,
        }

    obs_mean = float(np.mean(d))
    rng = np.random.default_rng(seed)
    boot_means = np.empty(n_boot, dtype=np.float64)

    if n <= exact_threshold:
        batch_size = min(500, n_boot)
        for s in range(0, n_boot, batch_size):
            e = min(s + batch_size, n_boot)
            idx = rng.integers(0, n, size=(e - s, n))
            boot_means[s:e] = d[idx].mean(axis=1)
    else:
        b_ids = rng.integers(0, n_buckets, size=n)
        b_sums = np.bincount(b_ids, weights=d, minlength=n_buckets)
        b_cnts = np.bincount(b_ids, minlength=n_buckets).astype(np.float64)
        valid = b_cnts > 0
        b_sums = b_sums[valid]
        b_cnts = b_cnts[valid]
        m_eff = len(b_sums)
        batch_size = min(500, n_boot)
        for s in range(0, n_boot, batch_size):
            e = min(s + batch_size, n_boot)
            idx = rng.integers(0, m_eff, size=(e - s, m_eff))
            boot_means[s:e] = b_sums[idx].sum(axis=1) / b_cnts[idx].sum(axis=1)

    ci_low, ci_high = np.percentile(boot_means, [2.5, 97.5])
    # Centered bootstrap null test: dich tam ve 0 theo gia thuyet H0
    centered = np.abs(boot_means - float(np.mean(boot_means)))
    p_val = float((np.sum(centered >= abs(obs_mean)) + 1.0) / (n_boot + 1.0))

    return {
        "n_obs": float(n),
        "obs_mean_diff": obs_mean,
        "boot_mean_diff": float(np.mean(boot_means)),
        "boot_se": float(np.std(boot_means, ddof=1)),
        "boot_ci_low": float(ci_low),
        "boot_ci_high": float(ci_high),
        "boot_p_value": p_val,
    }


def evaluate_single_series(
    stat_mod: Any,
    series_base: np.ndarray,
    series_cand: np.ndarray,
    loss_type: str,
    n_boot: int,
    max_wilcoxon: int,
    seed: int,
) -> dict[str, Any]:
    """Chay du 3 kiem dinh (Wilcoxon, DM HAC, Paired Bootstrap) cho 1 cap chuoi."""
    l_base, l_cand, diff = stat_mod.compute_loss_series(
        series_base,
        series_cand,
        loss_type=loss_type,
        asym_weight=DEFAULT_ASYM_WEIGHT,
    )
    mean_base = float(np.mean(l_base))
    mean_cand = float(np.mean(l_cand))
    delta_loss = float(mean_cand - mean_base)
    delta_pct = (delta_loss / mean_base * 100.0) if abs(mean_base) > 1e-12 else np.nan

    wil = stat_mod.wilcoxon_signed_rank_test(
        series_base,
        series_cand,
        loss_type=loss_type,
        asym_weight=DEFAULT_ASYM_WEIGHT,
        max_samples=max_wilcoxon,
        seed=seed,
    )
    dm = stat_mod.diebold_mariano_test(
        series_base,
        series_cand,
        horizon=1,
        loss_type=loss_type,
        asym_weight=DEFAULT_ASYM_WEIGHT,
    )
    boot = paired_bootstrap_test(diff, n_boot=n_boot, seed=seed)

    wil_p = float(wil["p_value"]) if wil["p_value"] is not None else np.nan
    dm_p = float(dm["p_value"]) if dm["p_value"] is not None else np.nan
    boot_p = float(boot["boot_p_value"]) if boot["boot_p_value"] is not None else np.nan

    sig_w = bool(np.isfinite(wil_p) and wil_p < 0.001)
    sig_d = bool(np.isfinite(dm_p) and dm_p < 0.001)
    sig_b = bool(np.isfinite(boot_p) and boot_p < 0.001)

    return {
        "N_Obs": int(len(diff)),
        "N_Wilcoxon_Tested": int(wil["n_tested"]),
        "Base_Mean_Loss": mean_base,
        "Cand_Mean_Loss": mean_cand,
        "Delta_Loss": delta_loss,
        "Delta_Pct": float(delta_pct) if np.isfinite(delta_pct) else np.nan,
        "Wilcoxon_W": float(wil["w_stat"]) if np.isfinite(wil["w_stat"]) else np.nan,
        "Wilcoxon_p": wil_p,
        "DM_Stat": float(dm["dm_stat"]) if np.isfinite(dm["dm_stat"]) else np.nan,
        "DM_HAC_SE": float(dm["hac_se"]) if np.isfinite(dm["hac_se"]) else np.nan,
        "DM_p": dm_p,
        "Boot_Mean_Diff": float(boot["boot_mean_diff"]),
        "Boot_SE": float(boot["boot_se"]),
        "Boot_CI_Low": float(boot["boot_ci_low"]),
        "Boot_CI_High": float(boot["boot_ci_high"]),
        "Boot_p": boot_p,
        "Sig_Wilcoxon_001": sig_w,
        "Sig_DM_001": sig_d,
        "Sig_Boot_001": sig_b,
        "All_3_Sig_001": bool(sig_w and sig_d and sig_b),
    }


def summarize_by_folds(df_folds: pd.DataFrame) -> pd.DataFrame:
    """Tong hop ket qua kiem dinh qua 3 Folds."""
    group_cols = [
        "Pair_ID",
        "Base_Exp_ID",
        "Cand_Exp_ID",
        "Metric_Mode",
        "Loss_Type",
        "Model",
        "Stratum",
    ]
    rows: list[dict[str, Any]] = []
    for keys, grp in df_folds.groupby(group_cols, sort=False):
        pair_id, base_id, cand_id, mode, loss_type, model, stratum = keys
        rows.append(
            {
                "Pair_ID": pair_id,
                "Base_Exp_ID": base_id,
                "Cand_Exp_ID": cand_id,
                "Metric_Mode": mode,
                "Loss_Type": loss_type,
                "Model": model,
                "Stratum": stratum,
                "Folds_Count": int(len(grp)),
                "Mean_N_Obs": float(grp["N_Obs"].mean()),
                "Mean_Base_Loss": float(grp["Base_Mean_Loss"].mean()),
                "Mean_Cand_Loss": float(grp["Cand_Mean_Loss"].mean()),
                "Mean_Delta_Loss": float(grp["Delta_Loss"].mean()),
                "Mean_Delta_Pct": float(grp["Delta_Pct"].mean()),
                "Mean_DM_Stat": float(grp["DM_Stat"].mean()),
                "Max_Wilcoxon_p": float(grp["Wilcoxon_p"].max()),
                "Max_DM_p": float(grp["DM_p"].max()),
                "Max_Boot_p": float(grp["Boot_p"].max()),
                "Mean_Boot_CI_Low": float(grp["Boot_CI_Low"].mean()),
                "Mean_Boot_CI_High": float(grp["Boot_CI_High"].mean()),
                "Folds_Sig_Wilcoxon_001": int(grp["Sig_Wilcoxon_001"].sum()),
                "Folds_Sig_DM_001": int(grp["Sig_DM_001"].sum()),
                "Folds_Sig_Boot_001": int(grp["Sig_Boot_001"].sum()),
                "Folds_All_3_Sig_001": int(grp["All_3_Sig_001"].sum()),
                "All_Folds_Sig_001": bool(grp["All_3_Sig_001"].all()),
            }
        )
    return pd.DataFrame(rows)


def export_excel_report(
    df_folds: pd.DataFrame, df_summary: pd.DataFrame, xlsx_path: Path
) -> None:
    """Xuat file Excel gom 2 sheet Summary va By_Fold neu co openpyxl."""
    try:
        with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
            df_summary.to_excel(writer, sheet_name="Summary_3Folds", index=False)
            df_folds.to_excel(writer, sheet_name="By_Fold_Details", index=False)
    except ImportError:
        print("[WARN] Khong co openpyxl, bo qua xuat statistical_test_results.xlsx.")


def run_statistical_suite(
    runner1_pred_dir: str | Path,
    runner2_pred_dir: str | Path,
    output_dir: str | Path,
    stat_module_path: str | Path | None = None,
    n_boot: int = DEFAULT_N_BOOT,
    max_wilcoxon: int = DEFAULT_WILCOXON_MAX,
    seed: int = DEFAULT_SEED,
    comparisons: tuple[tuple[str, str, str, str, str, tuple[str, ...]], ...] | None = None,
    models: tuple[str, ...] = MODELS_ORDER,
    folds: tuple[str, ...] = FOLDS_ORDER,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Chay toan bo bo kiem dinh thong ke va luu CSV/XLSX ket qua."""
    t_start = time.time()
    stat_mod = load_stat_module(stat_module_path)
    r1_dir = resolve_runner_pred_dir(runner1_pred_dir, "runner1")
    r2_dir = resolve_runner_pred_dir(runner2_pred_dir, "runner2")
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    runner_dirs = {"runner1": r1_dir, "runner2": r2_dir}
    specs = comparisons or DEFAULT_COMPARISON_SPECS

    print(f"[INFO] Nhóm cơ sở/M1-M3 detailed_predictions: {r1_dir}")
    print(f"[INFO] Nhóm M4-M8/Combined detailed_predictions: {r2_dir}")
    print(f"[INFO] So cap doi sanh: {len(specs)} | Models: {len(models)} | Folds: {len(folds)}")

    # Nap cache eval_meta theo (runner_key, fold)
    meta_cache: dict[tuple[str, str], tuple[np.ndarray, np.ndarray | None]] = {}
    for r_key, r_dir in runner_dirs.items():
        for fold_num in folds:
            meta_cache[(r_key, fold_num)] = load_eval_meta(r_dir, fold_num)

    all_rows: list[dict[str, Any]] = []
    total_pairs = len(specs)

    for p_idx, (pair_id, base_runner, base_exp, cand_runner, cand_exp, modes) in enumerate(
        specs, start=1
    ):
        t_pair = time.time()
        need_intervals = "mpiw" in modes
        req_cols = ["row_id", "y_pred"] + (["lower_90", "upper_90"] if need_intervals else [])

        for fold_num in folds:
            base_meta = meta_cache[(base_runner, fold_num)]
            cand_meta = meta_cache[(cand_runner, fold_num)]

            for model in models:
                b_path = find_pred_file(runner_dirs[base_runner], base_exp, model, fold_num)
                c_path = find_pred_file(runner_dirs[cand_runner], cand_exp, model, fold_num)

                b_df = _read_table(b_path, columns=req_cols)
                c_df = _read_table(c_path, columns=req_cols)

                aligned = align_pair_data(
                    base_meta, cand_meta, b_df, c_df, need_intervals=need_intervals
                )
                del b_df, c_df

                y_true = aligned["y_true"]
                yp_base = aligned["y_pred_base"]
                yp_cand = aligned["y_pred_cand"]
                assert y_true is not None and yp_base is not None and yp_cand is not None

                err_base_all = yp_base - y_true
                err_cand_all = yp_cand - y_true
                w_base_all = aligned["width_base"]
                w_cand_all = aligned["width_cand"]
                masks = build_stratum_masks(y_true)

                for stratum in STRATA_ORDER:
                    mask = masks[stratum]
                    if int(np.sum(mask)) < 20:
                        continue

                    for mode in modes:
                        if mode == "mpiw":
                            assert w_base_all is not None and w_cand_all is not None
                            s_base = w_base_all[mask]
                            s_cand = w_cand_all[mask]
                            loss_arg = "abs"
                            metric_label = "MPIW_width"
                        elif mode == "asym":
                            s_base = err_base_all[mask]
                            s_cand = err_cand_all[mask]
                            loss_arg = "asym"
                            metric_label = "AsymCost_w2_5"
                        else:
                            s_base = err_base_all[mask]
                            s_cand = err_cand_all[mask]
                            loss_arg = "abs"
                            metric_label = "MAE_abs"

                        res = evaluate_single_series(
                            stat_mod=stat_mod,
                            series_base=s_base,
                            series_cand=s_cand,
                            loss_type=loss_arg,
                            n_boot=n_boot,
                            max_wilcoxon=max_wilcoxon,
                            seed=seed,
                        )
                        all_rows.append(
                            {
                                "Pair_ID": pair_id,
                                "Base_Runner": base_runner,
                                "Cand_Runner": cand_runner,
                                "Base_Exp_ID": base_exp,
                                "Cand_Exp_ID": cand_exp,
                                "Metric_Mode": metric_label,
                                "Loss_Type": loss_arg,
                                "Model": model,
                                "Fold": f"Fold_{fold_num}",
                                "Stratum": stratum,
                                **res,
                            }
                        )

                del aligned, y_true, yp_base, yp_cand, err_base_all, err_cand_all, masks
                gc.collect()

        print(
            f"[{p_idx}/{total_pairs}] Xong cap {pair_id} ({time.time() - t_pair:.1f}s) "
            f"| Tong dong: {len(all_rows)}"
        )

    df_folds = pd.DataFrame(all_rows)
    df_summary = summarize_by_folds(df_folds)

    folds_csv = out_dir / "statistical_test_results.csv"
    summary_csv = out_dir / "statistical_test_summary.csv"
    xlsx_path = out_dir / "statistical_test_results.xlsx"

    df_folds.to_csv(folds_csv, index=False, encoding="utf-8-sig")
    df_summary.to_csv(summary_csv, index=False, encoding="utf-8-sig")
    export_excel_report(df_folds, df_summary, xlsx_path)

    print(
        f"[DONE] Hoan tat {len(df_folds)} dong kiem dinh ({len(df_summary)} dong tong hop) "
        f"sau {time.time() - t_start:.1f}s -> {out_dir}"
    )
    return df_folds, df_summary


def main() -> None:
    """Diem vao CLI."""
    parser = argparse.ArgumentParser(
        description="Chay kiem dinh Wilcoxon, DM va Paired Bootstrap tren 6 phan tang."
    )
    parser.add_argument("--runner1-dir", required=True, help="Thu muc Nhóm cơ sở/M1-M3")
    parser.add_argument("--runner2-dir", required=True, help="Thu muc Nhóm M4-M8/Combined")
    parser.add_argument("--output-dir", required=True, help="Thu muc luu ket qua")
    parser.add_argument("--stat-module", default=None, help="Duong dan file wilcoxon_dm.py")
    parser.add_argument("--n-boot", type=int, default=DEFAULT_N_BOOT)
    parser.add_argument("--max-wilcoxon", type=int, default=DEFAULT_WILCOXON_MAX)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    run_statistical_suite(
        runner1_pred_dir=args.runner1_dir,
        runner2_pred_dir=args.runner2_dir,
        output_dir=args.output_dir,
        stat_module_path=args.stat_module,
        n_boot=args.n_boot,
        max_wilcoxon=args.max_wilcoxon,
        seed=args.seed,
    )


if __name__ == "__main__":
    main()
