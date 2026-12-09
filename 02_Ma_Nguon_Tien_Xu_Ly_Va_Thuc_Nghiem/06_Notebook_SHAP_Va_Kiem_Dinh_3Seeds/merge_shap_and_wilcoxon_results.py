"""Gop ket qua 6 notebook SHAP va 5 notebook Wilcoxon sau khi chay Kaggle.

Chuc nang:
1. Giai nen & tong hop 6 goi SHAP (1 GPU XGBoost + 5 CPU CatBoost) cho 12
   cau hinh x 2 mo hinh tren toan bo ~3.48M dong Eval Fold 3 vao
   ``05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/shap_3m/``.
2. Gop 5 bang CSV Wilcoxon tho (``Wilcoxon_01..05``), hieu chinh
   Holm-Bonferroni thong nhat cho ca ``Trip_p_wilcoxon`` va
   ``Row_p_wilcoxon``, va xuat 2 bang tong hop 35 bien the x 9 luot x 6 tang.
"""

# 1. Thu vien chuan
import argparse
from pathlib import Path
import zipfile

# 2. Thu vien ben thu ba
import numpy as np
import pandas as pd


HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
DEST_ROOT = (
    REPO_ROOT
    / "05_Output_Cac_Notebook"
    / "11_Phan_Tich_Bo_Sung_3Seeds"
)
SHAP_DEST = DEST_ROOT / "shap_3m"


def holm_bonferroni(p_values: list[float]) -> list[float]:
    """Hieu chinh Holm-Bonferroni cho mot ho p-value."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(
        enumerate(p_values),
        key=lambda x: (np.isnan(x[1]), x[1]),
    )
    adj = [np.nan] * m
    prev = 0.0
    valid_n = sum(1 for _, p in indexed if not np.isnan(p))
    for rank, (orig_idx, p_val) in enumerate(indexed):
        if np.isnan(p_val):
            adj[orig_idx] = np.nan
            continue
        val = min(1.0, max(prev, float(p_val) * (valid_n - rank)))
        adj[orig_idx] = val
        prev = val
    return adj


def merge_wilcoxon_shards(wilcoxon_dir: Path, out_dir: Path) -> None:
    """Gop 5 shard Wilcoxon, ap dung Holm-Bonferroni va xuat bang 9 luot."""
    csvs = sorted(wilcoxon_dir.rglob("*_wilcoxon_raw.csv"))
    if not csvs:
        print(f"[SKIP] Khong tim thay *_wilcoxon_raw.csv trong {wilcoxon_dir}")
        return

    frames = [pd.read_csv(p) for p in csvs]
    df = pd.concat(frames, ignore_index=True).drop_duplicates(
        subset=[
            "Ref_Baseline",
            "Cand_Variant",
            "Metric_Mode",
            "Seed",
            "Fold",
            "Model",
            "Horizon",
        ],
        keep="last",
    ).reset_index(drop=True)

    df["Trip_p_holm"] = np.nan
    df["Row_p_holm"] = np.nan
    group_cols = ["Ref_Baseline", "Metric_Mode", "Seed", "Fold", "Horizon"]
    for _, idx in df.groupby(group_cols).groups.items():
        idx_list = list(idx)
        df.loc[idx_list, "Trip_p_holm"] = holm_bonferroni(
            df.loc[idx_list, "Trip_p_wilcoxon"].tolist()
        )
        df.loc[idx_list, "Row_p_holm"] = holm_bonferroni(
            df.loc[idx_list, "Row_p_wilcoxon"].tolist()
        )

    df["Sig_Trip_p05"] = df["Trip_p_holm"] < 0.05
    df["Sig_Row_p05"] = df["Row_p_holm"] < 0.05

    out_dir.mkdir(parents=True, exist_ok=True)
    full_p = out_dir / "wilcoxon_full_35variants_9runs_6horizons.csv"
    df.to_csv(full_p, index=False, encoding="utf-8-sig")

    summary_rows = []
    sum_cols = ["Ref_Baseline", "Cand_Variant", "Metric_Mode", "Model", "Horizon"]
    for keys, grp in df.groupby(sum_cols, sort=True):
        ref_b, cand_v, m_mode, mod, hz = keys
        tp_h = pd.to_numeric(grp["Trip_p_holm"], errors="coerce").dropna()
        rp_h = pd.to_numeric(grp["Row_p_holm"], errors="coerce").dropna()
        summary_rows.append(
            {
                "Ref_Baseline": ref_b,
                "Cand_Variant": cand_v,
                "Metric_Mode": m_mode,
                "Model": mod,
                "Horizon": hz,
                "N_Runs": int(len(grp)),
                "N_Common_Rows_mean": int(round(grp["N_Common_Rows"].mean())),
                "N_Common_Trips_mean": int(round(grp["N_Common_Trips"].mean())),
                "Base_Mean_avg": round(float(grp["Base_Mean"].mean()), 6),
                "Cand_Mean_avg": round(float(grp["Cand_Mean"].mean()), 6),
                "Delta_Mean": round(float(grp["Delta"].mean()), 6),
                "Trip_Win_Rate_avg": round(
                    float(grp["Trip_Win_Rate_pct"].mean()), 4
                ),
                "Row_Win_Rate_avg": round(
                    float(grp["Row_Win_Rate_pct"].mean()), 4
                ),
                "Median_Trip_p_holm": float(tp_h.median()) if len(tp_h) else np.nan,
                "Max_Trip_p_holm": float(tp_h.max()) if len(tp_h) else np.nan,
                "Sig_Trip_Folds_of_9": int((grp["Sig_Trip_p05"] == True).sum()),
                "Median_Row_p_holm": float(rp_h.median()) if len(rp_h) else np.nan,
                "Max_Row_p_holm": float(rp_h.max()) if len(rp_h) else np.nan,
                "Sig_Row_Folds_of_9": int((grp["Sig_Row_p05"] == True).sum()),
            }
        )

    sum_df = pd.DataFrame(summary_rows)
    sum_p = out_dir / "wilcoxon_summary_9runs_35variants.csv"
    sum_df.to_csv(sum_p, index=False, encoding="utf-8-sig")
    print(f"[OK] Merged {len(csvs)} shards -> {full_p.name} ({len(df):,} rows)")
    print(f"[OK] Summary -> {sum_p.name} ({len(sum_df):,} rows)")


def merge_shap_outputs(shap_dir: Path, out_dir: Path) -> None:
    """Giai nen va gop toan bo output 6 notebook SHAP vao shap_3m/."""
    out_dir.mkdir(parents=True, exist_ok=True)
    zips = sorted(shap_dir.rglob("shap_*_outputs.zip"))
    for zp in zips:
        with zipfile.ZipFile(zp, "r") as zf:
            for member in zf.namelist():
                if member.endswith("/") or ".." in member:
                    continue
                target = out_dir / Path(member).name
                target.write_bytes(zf.read(member))

    for fp in sorted(shap_dir.rglob("shap_*")):
        if fp.is_file() and fp.suffix in (".csv", ".png", ".pdf"):
            target = out_dir / fp.name
            if fp.resolve() != target.resolve():
                target.write_bytes(fp.read_bytes())

    audit_files = sorted(out_dir.glob("shap_additivity_check_*.csv"))
    if audit_files:
        df_a = pd.concat(
            [pd.read_csv(f) for f in audit_files], ignore_index=True
        )
        df_a.to_csv(
            out_dir / "shap_additivity_check_all12_2models.csv",
            index=False,
            encoding="utf-8-sig",
        )
        print(f"[OK] Merged SHAP additivity: {len(df_a)} runs")

    rank_files = sorted(out_dir.glob("shap_feature_ranking_*.csv"))
    if rank_files:
        r_frames = []
        for f in rank_files:
            d = pd.read_csv(f)
            d.insert(0, "tag", f.stem.replace("shap_feature_ranking_", ""))
            r_frames.append(d)
        df_r = pd.concat(r_frames, ignore_index=True)
        df_r.to_csv(
            out_dir / "shap_feature_ranking_all12_2models.csv",
            index=False,
            encoding="utf-8-sig",
        )
        print(f"[OK] Merged SHAP rankings: {len(df_r)} rows")

    hz_files = sorted(out_dir.glob("shap_stratified_horizons_*.csv"))
    if hz_files:
        df_h = pd.concat([pd.read_csv(f) for f in hz_files], ignore_index=True)
        df_h.to_csv(
            out_dir / "shap_stratified_horizons_all12_2models.csv",
            index=False,
            encoding="utf-8-sig",
        )
        print(f"[OK] Merged SHAP horizons: {len(df_h)} rows")


def main() -> int:
    """Chay CLI gop SHAP va Wilcoxon."""
    parser = argparse.ArgumentParser(
        description="Gop output Kaggle SHAP va Wilcoxon 3-seed"
    )
    parser.add_argument("--shap-dir", type=Path, default=None)
    parser.add_argument("--wilcoxon-dir", type=Path, default=None)
    args = parser.parse_args()

    if args.shap_dir:
        merge_shap_outputs(args.shap_dir, SHAP_DEST)
    if args.wilcoxon_dir:
        merge_wilcoxon_shards(args.wilcoxon_dir, DEST_ROOT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
