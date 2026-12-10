"""Sinh 6 bieu do chuan 3-seed (300 DPI PNG+PDF) va Workbook ROI 3-seed (5 sheets).

Xuat vao:
- 05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/charts/
- 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/
- 05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/Maritime_Logistics_ROI_Model_3Seeds.xlsx
- 06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem/roi_model/Maritime_Logistics_ROI_Model.xlsx
"""

import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_ROOT = REPO_ROOT / "05_Output_Cac_Notebook"
MOD09 = OUT_ROOT / "09_Notebook_Tach_Le_Tung_Module"
COMB10 = OUT_ROOT / "10_Ket_Hop_Module_Va_Lam_Giau_3Seeds"
SUP11 = OUT_ROOT / "11_Phan_Tich_Bo_Sung_3Seeds"

CHART_DEST_11 = SUP11 / "charts"
CHART_DEST_TV04 = (
    REPO_ROOT
    / "06_Dong_Gop_Cac_Thanh_Vien"
    / "Thanh_Vien_04_HuynhChiKien"
    / "buoc4_bieu_do"
)
ROI_DEST_11 = SUP11 / "Maritime_Logistics_ROI_Model_3Seeds.xlsx"
ROI_DEST_TV06 = (
    REPO_ROOT
    / "06_Dong_Gop_Cac_Thanh_Vien"
    / "Thanh_Vien_06_LeSyLiem"
    / "roi_model"
    / "Maritime_Logistics_ROI_Model.xlsx"
)

NAVY = "#1B365D"
TEAL = "#0284C7"
ORANGE = "#EA580C"
GREEN = "#15803D"
SLATE = "#475569"
RED = "#DC2626"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.8


def _save_fig(fig: plt.Figure, stem: str) -> None:
    """Luu bieu do PNG (300 DPI) va PDF vao ca 11_ va TV04."""
    CHART_DEST_11.mkdir(parents=True, exist_ok=True)
    CHART_DEST_TV04.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        p1 = CHART_DEST_11 / f"{stem}.{ext}"
        p2 = CHART_DEST_TV04 / f"{stem}.{ext}"
        fig.savefig(p1, dpi=300, bbox_inches="tight")
        shutil.copy2(p1, p2)
    plt.close(fig)


def make_fig1_architecture() -> None:
    """Fig 1: So do kien truc Engine v2.1 (3-Seed, 49/49 Kaggle notebooks)."""
    fig, ax = plt.subplots(figsize=(13.5, 7.2))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    ax.text(
        50,
        96,
        "KIẾN TRÚC PIPELINE ENGINE V2.1 (3 SEEDS: 42, 100, 999) - DỰ BÁO ETA HÀNG HẢI",
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=NAVY,
    )
    ax.text(
        50,
        91.5,
        "Zero Data Leakage | 49/49 Notebook Kaggle (2,268 lượt đối chiếu) | 7 Mô hình (3 GBDT + 4 Deep Learning)",
        ha="center",
        va="center",
        fontsize=9.5,
        color=SLATE,
    )

    boxes = [
        (
            2,
            56,
            22,
            30,
            "#EFF6FF",
            TEAL,
            "1. DỮ LIỆU & CHIA TẬP",
            "• AIS NOAA 2025 (Q1–Q4)\n• Cargo (70-79) & Tanker (80-89)\n• RECOVER_Q1_RAW_NANS = True\n• Tách 80% Fit / 10% Val_ES\n  / 10% Val_Cal theo trip_id\n• Expanding Window 3 Folds\n  (2,500 trips/quý)",
        ),
        (
            27,
            56,
            23,
            30,
            "#F0FDF4",
            GREEN,
            "2. BÓC TÁCH 8 MODULE",
            "• M1: Lọc nhảy GPS nhân quả\n• M2: ffill(6) + cascade_3level\n• M3: Động học hướng bến G1..G5\n• M4: Thời tiết RTMA (+12 biến)\n• M5: Chọn lọc MI + log1p(Y)\n• M6: AsymLoss (w = 1 + α)\n• M7: Conformal 8 cụm\n• M8: Cụm Hungarian + C10 + MoE",
        ),
        (
            53,
            56,
            22,
            30,
            "#FFF7ED",
            ORANGE,
            "3. KẾT HỢP (C0 → C3)",
            "• C0_Baseline (20 feats)\n• C1_M1_M2_M3_M7 (40 feats)\n• C2_Plus_M4_M8 (57 feats):\n  Kỷ lục All = 106.12h (CatBoost)\n• C3_Full_Log1p (57 feats+log1p):\n  Kỷ lục LE_168h = 20.89h (XGB)\n  LE_168h R² = 0.2237 | 9/9 Sig",
        ),
        (
            78,
            56,
            20,
            30,
            "#F8FAFC",
            NAVY,
            "4. TRIỂN KHAI & DEMO",
            "• Streamlit 4 Tab (3-Seed):\n  XGBoost / CatBoost / LGBM\n• Biên an toàn Conformal 90%\n• Giám sát PSI (>0.25) & JSD\n• 4 Chế độ lỗi & Retrain\n• Quy đổi Business ROI (USD)\n• Ẩn danh MMSI (SHA-256)",
        ),
    ]

    for x, y, w, h, fc, ec, title, body in boxes:
        patch = mpatches.FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.8,rounding_size=1.5",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.8,
        )
        ax.add_patch(patch)
        ax.text(
            x + w / 2,
            y + h - 2.5,
            title,
            ha="center",
            va="top",
            fontsize=9.5,
            fontweight="bold",
            color=ec,
        )
        ax.text(
            x + 1.0,
            y + h - 6.5,
            body,
            ha="left",
            va="top",
            fontsize=8.2,
            color="#1E293B",
            linespacing=1.42,
        )

    for x1, x2 in [(24.6, 26.4), (50.6, 52.4), (75.6, 77.4)]:
        ax.annotate(
            "",
            xy=(x2, 71),
            xytext=(x1, 71),
            arrowprops=dict(arrowstyle="->,head_width=0.35", lw=2.0, color=NAVY),
        )

    # Bottom summary strip
    bot = mpatches.FancyBboxPatch(
        (2, 12),
        96,
        36,
        boxstyle="round,pad=0.8,rounding_size=1.5",
        facecolor="#F8FAFC",
        edgecolor="#94A3B8",
        linewidth=1.2,
    )
    ax.add_patch(bot)
    ax.text(
        50,
        44.5,
        "KIỂM TOÁN TÁI LẬP & PHÂN TẦNG ĐÁNH GIÁ (TRUNG BÌNH 9 LƯỢT 3 SEEDS × 3 FOLDS)",
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color=NAVY,
    )
    cols_info = [
        (
            4,
            "Kiểm toán Parity (2,268 lượt)",
            "• 4 DL trên GPU (1,296/1,296): |ΔMAE| ≤ 0.000050h\n"
            "• LightGBM CPU: mean |Δ| = 0.0617h (156/324 ≤ 1e-4h)\n"
            "• Toàn bộ số liệu báo cáo dùng CSV chuẩn GPU 3-seed",
        ),
        (
            36,
            "Phân tầng Nghiệp vụ Đa cự ly",
            "• LE_168h (<=7 ngày, 79.05%): Điều độ cầu bến JIT\n"
            "  H1 <=24h (3.94h C3 XGB) | H2 24-72h | H3 72-168h\n"
            "• GT_168h (>7 ngày, 20.95%): Đuôi dài neo chờ (429–437h)",
        ),
        (
            69,
            "Kiểm định & Hiệu năng Chốt hạ",
            "• Wilcoxon theo trip_id + Holm-Bonferroni: 9/9 lượt p < 0.05\n"
            "• C2 CatBoost: MAE All 106.12 ± 4.28h (tốt nhất toàn cục)\n"
            "• M7_Adaptive: giữ PICP 90.90–91.57%, thu hẹp MPIW -77..87h",
        ),
    ]
    for cx, ctitle, cbody in cols_info:
        ax.text(cx, 37.5, ctitle, ha="left", va="top", fontsize=9.2, fontweight="bold", color=TEAL)
        ax.text(cx, 32.5, cbody, ha="left", va="top", fontsize=8.3, color="#1E293B", linespacing=1.5)

    _save_fig(fig, "fig1_engine_v2_architecture")


def make_fig2_b0_stratified() -> None:
    """Fig 2: Doi chuan Baseline B0 7 mo hinh (All vs LE_168h vs GT_168h)."""
    df = pd.read_csv(
        MOD09 / "00_Baseline/results/baseline_v2_master_summary_mean_std.csv"
    ).sort_values("MAE_hours_mean")

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.4))
    y_pos = np.arange(len(df))
    colors = [TEAL if m in ("XGBoost", "CatBoost", "LightGBM") else ORANGE for m in df["Model"]]

    # Panel A: All
    ax = axes[0]
    ax.barh(
        y_pos,
        df["MAE_hours_mean"],
        xerr=df["MAE_hours_std"],
        color=colors,
        alpha=0.88,
        capsize=4,
        ecolor="#1E293B",
    )
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df["Model"], fontsize=9.5, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlabel("MAE Toàn cục `All` (giờ, Mean ± Std qua 3 seeds)", fontsize=9.5)
    ax.set_title("(a) Hiệu năng Toàn cục `All` (100% tập Eval)", fontsize=10.5, fontweight="bold", color=NAVY)
    ax.set_xlim(98, 120)
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    for i, (_, r) in enumerate(df.iterrows()):
        ax.text(
            r["MAE_hours_mean"] + r["MAE_hours_std"] + 0.3,
            i,
            f"{r['MAE_hours_mean']:.2f} ± {r['MAE_hours_std']:.2f}h",
            va="center",
            fontsize=8.3,
        )

    # Panel B: LE_168h
    df_le = df.sort_values("LE168_MAE_hours_mean")
    ax2 = axes[1]
    colors_le = [TEAL if m in ("XGBoost", "CatBoost", "LightGBM") else ORANGE for m in df_le["Model"]]
    ax2.barh(
        y_pos,
        df_le["LE168_MAE_hours_mean"],
        xerr=df_le["LE168_MAE_hours_std"],
        color=colors_le,
        alpha=0.88,
        capsize=4,
        ecolor="#1E293B",
    )
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(df_le["Model"], fontsize=9.5, fontweight="bold")
    ax2.invert_yaxis()
    ax2.set_xlabel("MAE Điều độ `LE_168h` (giờ, Mean ± Std qua 3 seeds)", fontsize=9.5)
    ax2.set_title("(b) Tầng Điều phối Cầu bến `LE_168h` (79.05% dữ liệu)", fontsize=10.5, fontweight="bold", color=NAVY)
    ax2.set_xlim(21, 27.5)
    ax2.grid(axis="x", linestyle="--", alpha=0.4)
    for i, (_, r) in enumerate(df_le.iterrows()):
        ax2.text(
            r["LE168_MAE_hours_mean"] + r["LE168_MAE_hours_std"] + 0.12,
            i,
            f"{r['LE168_MAE_hours_mean']:.2f} ± {r['LE168_MAE_hours_std']:.2f}h",
            va="center",
            fontsize=8.3,
        )

    leg = [
        mpatches.Patch(color=TEAL, label="Nhóm GBDT (XGBoost, CatBoost, LightGBM)"),
        mpatches.Patch(color=ORANGE, label="Nhóm Deep Learning (Bi-LSTM, ST-GNN, PatchTST, TFT)"),
    ]
    fig.legend(handles=leg, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle(
        "BASELINE B0 (ENGINE V2.1 - 3 SEEDS): ĐỐI SÁNH 7 MÔ HÌNH THEO PHÂN TẦNG",
        fontsize=12.5,
        fontweight="bold",
        color=NAVY,
        y=1.02,
    )
    plt.tight_layout()
    _save_fig(fig, "fig2_b0_7models_stratified")


def make_fig3_ablation_deltas() -> None:
    """Fig 3: Delta MAE All & LE_168h cua dai dien M1..M8 + C2 + C3 (3-Seed)."""
    b0 = pd.read_csv(MOD09 / "00_Baseline/results/baseline_v2_master_summary_mean_std.csv").set_index("Model")
    m1 = pd.read_csv(MOD09 / "M1_Loc_Ngoai_Lai/results/m1_v2_master_summary_mean_std.csv")
    m2 = pd.read_csv(MOD09 / "M2_Dien_Khuyet/results/m2_v2_master_summary_mean_std.csv")
    m3 = pd.read_csv(MOD09 / "M3_Tao_Dac_Trung/results/m3_v2_master_summary_mean_std.csv")
    m4 = pd.read_csv(MOD09 / "M4_Thoi_Tiet_RTMA/results/m4_v2_master_summary_mean_std.csv")
    m5 = pd.read_csv(MOD09 / "M5_Chon_Loc_Dac_Trung/results/m5_v2_master_summary_mean_std.csv")
    m6 = pd.read_csv(MOD09 / "M6_Mat_Mat_Bat_Doi_Xung/results/m6_v2_master_summary_mean_std.csv")
    m8 = pd.read_csv(MOD09 / "M8_Lam_Giau_Cum_Chuoi_Thoi_Gian/results/m8_v2_master_summary_mean_std.csv")
    enr = pd.read_csv(COMB10 / "Lam_Giau_3Seeds/results/enrichment_3seed_mean_std.csv")
    comb = pd.read_csv(COMB10 / "Ket_Hop_Module_3Seeds/results/combined_3seed_mean_std.csv")

    def row_of(df, v, m):
        return df[(df["Variant"] == v) & (df["Model"] == m)].iloc[0]

    items = [
        ("M1_b (Bi-LSTM vs B0 nội bộ)", row_of(m1, "m1_b", "Bi-LSTM"), row_of(m1, "baseline", "Bi-LSTM")),
        ("M2_V4 (Bi-LSTM vs V0 nội bộ)", row_of(m2, "V4_Full_Combined", "Bi-LSTM"), row_of(m2, "V0_Baseline", "Bi-LSTM")),
        ("M3_G1 (CatBoost vs B0)", row_of(m3, "EXP1_G1_Berth", "CatBoost"), b0.loc["CatBoost"]),
        ("M4_RTMA (TFT vs B0)", m4[m4["Model"] == "TFT"].iloc[0], b0.loc["TFT"]),
        ("M5_ST1_log1p (CatBoost vs B0)", row_of(m5, "ST1_mi16_log1p", "CatBoost"), b0.loc["CatBoost"]),
        ("M6_V3_a2.5 (CatBoost vs V0c)", row_of(m6, "V3_a2.5", "CatBoost"), row_of(m6, "V0c_a0.0", "CatBoost")),
        ("M8_C10 (CatBoost vs EXP0)", row_of(m8, "EXP2_TH2b_C10_Series", "CatBoost"), row_of(enr, "EXP0_BASELINE", "CatBoost")),
        ("C2_Plus_M4_M8 (CatBoost vs B0)", row_of(comb, "C2_Plus_M4_M8", "CatBoost"), b0.loc["CatBoost"]),
        ("C3_Full_Log1p (XGBoost vs B0)", row_of(comb, "C3_Full_Log1p", "XGBoost"), b0.loc["XGBoost"]),
    ]

    labels = [it[0] for it in items]
    d_all = [float(it[1]["MAE_hours_mean"] - it[2]["MAE_hours_mean"]) for it in items]
    d_le = [float(it[1]["LE168_MAE_hours_mean"] - it[2]["LE168_MAE_hours_mean"]) for it in items]

    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.8))
    y = np.arange(len(labels))
    for ax, vals, title, xlim in [
        (axes[0], d_all, "(a) Chênh lệch ΔMAE `All` (giờ, âm = tốt hơn)", (-4.2, 8.8)),
        (axes[1], d_le, "(b) Chênh lệch ΔMAE `LE_168h` (giờ, âm = tốt hơn)", (-4.2, 8.8)),
    ]:
        cols = [GREEN if v < 0 else RED for v in vals]
        ax.barh(y, vals, color=cols, alpha=0.88)
        ax.axvline(0.0, color="#1E293B", linewidth=1.0)
        ax.set_yticks(y)
        ax.set_yticklabels(labels if ax is axes[0] else [""] * len(labels), fontsize=8.8, fontweight="bold")
        ax.invert_yaxis()
        ax.set_xlim(*xlim)
        ax.set_title(title, fontsize=10.3, fontweight="bold", color=NAVY)
        ax.grid(axis="x", linestyle="--", alpha=0.4)
        for i, v in enumerate(vals):
            offset = -0.15 if v < 0 else 0.15
            ha = "right" if v < 0 else "left"
            ax.text(v + offset, i, f"{v:+.3f}h", va="center", ha=ha, fontsize=8.3, fontweight="bold")

    fig.suptitle(
        "ABLATION STUDY 3 SEEDS (M1–M8) & KẾT HỢP ĐA MODULE (C2, C3): MỨC CẢI THIỆN MAE",
        fontsize=12.2,
        fontweight="bold",
        color=NAVY,
        y=1.01,
    )
    plt.tight_layout()
    _save_fig(fig, "fig3_delta_ablation_m1_m7")


def make_fig4_m6_m7() -> None:
    """Fig 4: Chuyen sau M6 (AsymCost vs Underpred) va M7 (PICP vs MPIW)."""
    m6 = pd.read_csv(MOD09 / "M6_Mat_Mat_Bat_Doi_Xung/results/m6_v2_master_summary_mean_std.csv")
    m7 = pd.read_csv(MOD09 / "M7_Gom_Cum_Khoang_Sai_So/results/m7_v2_master_summary_mean_std.csv")

    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.5))
    var_order = ["V0c_a0.0", "A0.5_a0.5", "V1_a1.0", "V2_a1.5", "A2.0_a2.0", "V3_a2.5"]
    x = np.arange(len(var_order))

    ax1 = axes[0]
    ax1_r = ax1.twinx()
    for mod, col, mk in [("CatBoost", TEAL, "o"), ("LightGBM", GREEN, "s"), ("ST-GNN", ORANGE, "^")]:
        sub = m6[m6["Model"] == mod].set_index("Variant").loc[var_order]
        ax1.plot(x, sub["AsymCost_w2_5_mean"] / 1000.0, marker=mk, color=col, lw=2.0, label=f"{mod} AsymCost (k)")
        ax1_r.plot(x, sub["Underprediction_pct_mean"], marker=mk, linestyle="--", color=col, alpha=0.65, lw=1.6, label=f"{mod} Under %")
    ax1.set_xticks(x)
    ax1.set_xticklabels(["0.0", "0.5", "1.0", "1.5", "2.0", "2.5"], fontsize=9)
    ax1.set_xlabel("Hệ số phạt bất đối xứng α (w = 1 + α)", fontsize=9.5)
    ax1.set_ylabel("AsymCost `All` (nghìn, nét liền)", fontsize=9.5, color=NAVY)
    ax1_r.set_ylabel("Tỷ lệ dự báo sớm Under_pct (%, nét đứt)", fontsize=9.5, color=SLATE)
    ax1.set_title("(a) M6 (3 Seeds): Đánh đổi AsymCost vs Underprediction", fontsize=10.3, fontweight="bold", color=NAVY)
    ax1.grid(True, linestyle="--", alpha=0.35)
    lines1, labels1 = ax1.get_legend_handles_labels()
    ax1.legend(lines1, labels1, loc="lower left", fontsize=8.0, frameon=True)

    ax2 = axes[1]
    models = ["CatBoost", "XGBoost", "LightGBM", "Bi-LSTM", "ST-GNN", "PatchTST", "TFT"]
    g_df = m7[m7["Variant"] == "M7_Global"].set_index("Model").loc[models]
    a_df = m7[m7["Variant"] == "M7_Adaptive"].set_index("Model").loc[models]
    xm = np.arange(len(models))
    w = 0.36
    ax2.bar(xm - w / 2, g_df["MPIW_hours_mean"], width=w, color="#94A3B8", label="M7_Global MPIW (h)")
    ax2.bar(xm + w / 2, a_df["MPIW_hours_mean"], width=w, color=TEAL, label="M7_Adaptive MPIW (h)")
    ax2.set_xticks(xm)
    ax2.set_xticklabels(models, rotation=20, ha="right", fontsize=8.8)
    ax2.set_ylabel("Độ rộng khoảng tin cậy 90% MPIW (giờ)", fontsize=9.5)
    ax2.set_ylim(850, 1100)
    ax2.set_title("(b) M7 (3 Seeds): Thu hẹp MPIW & Giữ PICP `LE_168h` > 92.9%", fontsize=10.3, fontweight="bold", color=NAVY)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    for i, mod in enumerate(models):
        diff = a_df.loc[mod, "MPIW_hours_mean"] - g_df.loc[mod, "MPIW_hours_mean"]
        picp = a_df.loc[mod, "LE168_PICP_90_pct_mean"]
        ax2.text(
            i + w / 2,
            a_df.loc[mod, "MPIW_hours_mean"] + 5,
            f"{diff:+.0f}h\n({picp:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=7.3,
            fontweight="bold",
            color=NAVY,
        )
    ax2.legend(loc="upper right", fontsize=8.3, frameon=True)

    fig.suptitle(
        "CHỈ SỐ CHUYÊN BIỆT NGHIỆP VỤ (3 SEEDS): M6 BẤT ĐỐI XỨNG & M7 CONFORMAL 8 CỤM",
        fontsize=12.0,
        fontweight="bold",
        color=NAVY,
        y=1.01,
    )
    plt.tight_layout()
    _save_fig(fig, "fig4_m6_m7_specialized_metrics")


def make_fig5_and_fig6_fold3() -> None:
    """Fig 5 & Fig 6: Phan phoi phan du & MAE 4 tang (Fold 3 Seed 42, B0 vs C3)."""
    b0_dir = MOD09 / "00_Baseline/detailed_predictions/seed_42"
    c3_dir = COMB10 / "Ket_Hop_Module_3Seeds/detailed_predictions/seed_42"

    b0_cat = pd.read_parquet(b0_dir / "00_baseline_b0_Fold_3_CatBoost.parquet", columns=["y_true", "y_pred"])
    c3_xgb = pd.read_parquet(c3_dir / "combined_modules_c3_full_log1p_Fold_3_XGBoost.parquet", columns=["y_true", "y_pred"])

    # Fig 5: Residual distribution across 3 time groups
    groups = [
        ("<= 24h (Cận cảng)", lambda y: y <= 24.0, (-30, 30)),
        ("24 - 168h (Duyên hải & Ngoài khơi)", lambda y: (y > 24.0) & (y <= 168.0), (-150, 150)),
        ("> 168h (Đuôi dài neo chờ)", lambda y: y > 168.0, (-1000, 200)),
    ]
    fig5, axes = plt.subplots(1, 3, figsize=(14.5, 4.8))
    yb = b0_cat["y_true"].to_numpy()
    eb = (b0_cat["y_pred"] - b0_cat["y_true"]).to_numpy()
    yc = c3_xgb["y_true"].to_numpy()
    ec = (c3_xgb["y_pred"] - c3_xgb["y_true"]).to_numpy()

    for ax, (gtitle, mfn, (xmin, xmax)) in zip(axes, groups):
        mb = mfn(yb)
        mc = mfn(yc)
        bins = np.linspace(xmin, xmax, 60)
        ax.hist(np.clip(eb[mb], xmin, xmax), bins=bins, density=True, alpha=0.48, color="#64748B", label="B0 CatBoost")
        ax.hist(np.clip(ec[mc], xmin, xmax), bins=bins, density=True, alpha=0.58, color=TEAL, label="C3_Full_Log1p XGB")
        ax.axvline(0.0, color=RED, linestyle="--", linewidth=1.2)
        ax.set_title(gtitle, fontsize=9.8, fontweight="bold", color=NAVY)
        ax.set_xlabel("Sai số có dấu y_pred - y_true (giờ)", fontsize=8.8)
        ax.grid(True, linestyle="--", alpha=0.3)
        ax.legend(fontsize=8.0, loc="upper left")
    axes[0].set_ylabel("Mật độ phân phối", fontsize=9.0)
    fig5.suptitle(
        "PHÂN PHỐI PHẦN DƯ (FOLD 3 - SEED 42): BASELINE B0 CATBOOST VS C3_FULL_LOG1P XGBOOST",
        fontsize=11.8,
        fontweight="bold",
        color=NAVY,
        y=1.02,
    )
    plt.tight_layout()
    _save_fig(fig5, "fig5_residual_dist_3groups_b0_catboost")

    # Fig 6: 4-horizon MAE & Within_3h comparison
    hz_df = pd.read_csv(SUP11 / "time_group_4horizons_fold3_seed42.csv")
    h_order = ["H1_LE_24h", "H2_24_72h", "H3_72_168h", "H4_GT_168h"]
    h_labels = ["<=24h\n(Cận cảng)", "24-72h\n(Duyên hải)", "72-168h\n(Ngoài khơi)", ">168h\n(Đuôi dài)"]

    def get_vals(var, mod, col):
        sub = hz_df[(hz_df["Variant"] == var) & (hz_df["Model"] == mod)].set_index("Horizon").loc[h_order]
        return sub[col].to_numpy()

    fig6, axes6 = plt.subplots(1, 2, figsize=(13.6, 5.2))
    xh = np.arange(len(h_order))
    w = 0.27
    series_spec = [
        ("00_Baseline", "CatBoost", "B0 CatBoost", "#64748B", -w),
        ("00_Baseline", "XGBoost", "B0 XGBoost", ORANGE, 0.0),
        ("C3_Full_Log1p", "XGBoost", "C3_Full_Log1p XGBoost", TEAL, w),
    ]

    ax_l = axes6[0]
    for var, mod, lbl, col, off in series_spec:
        vals = get_vals(var, mod, "MAE")
        ax_l.bar(xh + off, vals, width=w, color=col, label=lbl, alpha=0.9)
        for i, v in enumerate(vals):
            ax_l.text(i + off, v + 3, f"{v:.1f}", ha="center", va="bottom", fontsize=7.2, fontweight="bold")
    ax_l.set_xticks(xh)
    ax_l.set_xticklabels(h_labels, fontsize=8.8)
    ax_l.set_ylabel("MAE (giờ)", fontsize=9.5)
    ax_l.set_title("(a) MAE theo 4 tầng cự ly thời gian (Fold 3)", fontsize=10.3, fontweight="bold", color=NAVY)
    ax_l.grid(axis="y", linestyle="--", alpha=0.35)
    ax_l.legend(fontsize=8.3, loc="upper left")

    ax_r = axes6[1]
    for var, mod, lbl, col, off in series_spec:
        vals = get_vals(var, mod, "Within_3h_pct")
        ax_r.bar(xh + off, vals, width=w, color=col, label=lbl, alpha=0.9)
        for i, v in enumerate(vals):
            ax_r.text(i + off, v + 0.8, f"{v:.1f}%", ha="center", va="bottom", fontsize=7.2, fontweight="bold")
    ax_r.set_xticks(xh)
    ax_r.set_xticklabels(h_labels, fontsize=8.8)
    ax_r.set_ylabel("Tỷ lệ sai số trong ngưỡng ±3 giờ (%)", fontsize=9.5)
    ax_r.set_ylim(0, 68)
    ax_r.set_title("(b) Tỷ lệ dự báo chính xác ±3h (Within_3h %)", fontsize=10.3, fontweight="bold", color=NAVY)
    ax_r.grid(axis="y", linestyle="--", alpha=0.35)
    ax_r.legend(fontsize=8.3, loc="upper right")

    fig6.suptitle(
        "HIỆU NĂNG THEO 4 TẦNG THỜI GIAN (FOLD 3 - SEED 42): C3_FULL_LOG1P ĐỘT PHÁ TẦNG <= 72H",
        fontsize=11.8,
        fontweight="bold",
        color=NAVY,
        y=1.02,
    )
    plt.tight_layout()
    _save_fig(fig6, "fig6_mae_3groups_b0_catboost")


def build_roi_workbook() -> None:
    """Tao Workbook Excel 5 sheet ROI 3-seed (100% cong thuc dong)."""
    b0 = pd.read_csv(MOD09 / "00_Baseline/results/baseline_v2_master_summary_mean_std.csv").set_index("Model")
    m6 = pd.read_csv(MOD09 / "M6_Mat_Mat_Bat_Doi_Xung/results/m6_v2_master_summary_mean_std.csv")
    m7 = pd.read_csv(MOD09 / "M7_Gom_Cum_Khoang_Sai_So/results/m7_v2_master_summary_mean_std.csv")
    m7_cl = pd.read_csv(MOD09 / "M7_Gom_Cum_Khoang_Sai_So/results/m7_v2_clusters_mean_std.csv")
    comb = pd.read_csv(COMB10 / "Ket_Hop_Module_3Seeds/results/combined_3seed_mean_std.csv")
    hz = pd.read_csv(SUP11 / "time_group_4horizons_fold3_seed42.csv")

    # Compute exact Tanker share from M7 Cluster table (Fold avg across models at Horizon=All)
    cl_all = m7_cl[(m7_cl["Variant"] == "M7_Adaptive") & (m7_cl["Level"] == "Cluster") & (m7_cl["Horizon"] == "All")]
    n_t1 = cl_all[cl_all["Is_Tanker"] == 1].groupby("Stage")["N_mean"].mean().sum()
    n_t0 = cl_all[cl_all["Is_Tanker"] == 0].groupby("Stage")["N_mean"].mean().sum()
    tanker_share = float(n_t1 / (n_t1 + n_t0))

    # Compute exact H1/H2/H3 shares within LE_168h from Fold 3 C3_XGBoost
    hz_c3 = hz[(hz["Variant"] == "C3_Full_Log1p") & (hz["Model"] == "XGBoost")].set_index("Horizon")
    n_le = float(hz_c3.loc["LE_168h", "N"])
    h1_sh = float(hz_c3.loc["H1_LE_24h", "N"] / n_le)
    h2_sh = float(hz_c3.loc["H2_24_72h", "N"] / n_le)
    h3_sh = float(hz_c3.loc["H3_72_168h", "N"] / n_le)
    le_share = float(hz_c3.loc["LE_168h", "Share_pct"] / 100.0)

    wb = openpyxl.Workbook()
    f_navy = PatternFill("solid", fgColor="1B365D")
    f_sub = PatternFill("solid", fgColor="2F5597")
    f_sec = PatternFill("solid", fgColor="D9E1F2")
    f_inp = PatternFill("solid", fgColor="FFF2CC")
    f_tot = PatternFill("solid", fgColor="E2EFDA")
    thin = Side(border_style="thin", color="BFBFBF")
    dbl = Side(border_style="double", color="1B365D")
    b_cell = Border(left=thin, right=thin, top=thin, bottom=thin)
    b_tot = Border(left=thin, right=thin, top=thin, bottom=dbl)

    ft_title = Font(name="Calibri", size=14, bold=True, color="1B365D")
    ft_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    ft_sec = Font(name="Calibri", size=11, bold=True, color="1B365D")
    ft_inp = Font(name="Calibri", size=10, bold=True, color="0000FF")
    ft_frm = Font(name="Calibri", size=10, bold=False, color="000000")
    ft_frm_b = Font(name="Calibri", size=10, bold=True, color="000000")
    ft_lnk = Font(name="Calibri", size=10, bold=False, color="008000")
    ft_lnk_b = Font(name="Calibri", size=10, bold=True, color="008000")

    def style_hdr(ws, row_idx, max_col):
        for c in range(1, max_col + 1):
            cell = ws.cell(row_idx, c)
            cell.fill = f_navy
            cell.font = ft_hdr
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = b_cell

    # --- Sheet 1: Assumptions_Inputs ---
    ws1 = wb.active
    ws1.title = "Assumptions_Inputs"
    ws1["A1"] = "THAM SỐ KINH TẾ & KỊCH BẢN VẬN HÀNH CẢNG (ENGINE V2.1 - 3 SEEDS)"
    ws1["A1"].font = ft_title
    ws1["A2"] = "Chữ XANH = Tham số đầu vào | Chữ ĐEN = Công thức động | Chữ XANH LÁ = Liên kết sheet | Đổi B4 để cập nhật cả 5 sheet."
    ws1["A4"] = "Active Scenario (Kịch bản kích hoạt):"
    ws1["A4"].font = ft_frm_b
    ws1["B4"] = "Base"
    ws1["B4"].fill = f_inp
    ws1["B4"].font = ft_inp
    ws1["C4"] = "Nhập Conservative, Base hoặc Optimistic"

    ws1["A6"] = "1. THAM SỐ ĐẦU VÀO NGHIỆP VỤ & TỶ TRỌNG THỰC NGHIỆM 3 SEEDS"
    ws1["A6"].font = ft_sec
    hdr1 = ["Tham số nghiệp vụ", "Đơn vị", "Conservative", "Base", "Optimistic", "Active Value", "Nguồn & Ghi chú"]
    for c, h in enumerate(hdr1, 1):
        ws1.cell(7, c, h)
    style_hdr(ws1, 7, 7)

    params = [
        ("Đơn giá nhân công cảng ILWU", "USD/giờ-công", 45.0, 56.85, 68.0, "ILWU-PMA West Coast benchmark", "$#,##0.00"),
        ("Quy mô tổ đội cẩu bờ STS", "Người/lượt", 8, 12, 16, "Định mức tổ đội bốc dỡ", "#,##0"),
        ("Tỷ lệ thu hồi thời gian chờ nhân công", "%", 0.15, 0.25, 0.35, "Hệ số khấu hao giờ MAE -> giờ công", "0.0%"),
        ("Chi phí lưu tàu Cargo & Container", "USD/ngày", 15800.0, 22500.0, 35000.0, "Kế hoạch nhóm DS317 (15.8k - 35k)", "$#,##0"),
        ("Chi phí lưu tàu Tanker / VLCC", "USD/ngày", 35000.0, 55000.0, 90500.0, "Kế hoạch nhóm DS317 (tới 90.5k)", "$#,##0"),
        ("Tỷ trọng tàu dầu Is_Tanker=1 (3-seed)", "%", tanker_share, tanker_share, tanker_share, "Tính từ m7_v2_clusters_mean_std.csv", "0.00%"),
        ("Quy mô lượt tàu cập cảng mẫu / năm", "Lượt/năm", 1800, 2400, 3200, "Cảng trung bình (~200 lượt/tháng)", "#,##0"),
        ("Tỷ trọng lưu lượng LE_168h (3-seed Fold 3)", "%", le_share, le_share, le_share, "Tính từ time_group_4horizons_fold3_seed42.csv", "0.00%"),
        ("Tỷ trọng H1 <=24h trong LE_168h", "%", h1_sh, h1_sh, h1_sh, "Cận cảng (N_H1 / N_LE168)", "0.00%"),
        ("Tỷ trọng H2 24-72h trong LE_168h", "%", h2_sh, h2_sh, h2_sh, "Duyên hải (N_H2 / N_LE168)", "0.00%"),
        ("Tỷ trọng H3 72-168h trong LE_168h", "%", h3_sh, h3_sh, h3_sh, "Ngoài khơi (N_H3 / N_LE168)", "0.00%"),
        ("Chi phí hoa tiêu & tàu lai chờ (H1 <=24h)", "USD/giờ", 450.0, 650.0, 900.0, "Chi phí chờ đội hoa tiêu + 2 tàu lai", "$#,##0"),
        ("Chi phí sự cố dự báo sớm (Underpred)", "USD/sự cố", 900.0, 1450.0, 2200.0, "Điều động khẩn ILWU khi tàu đến sớm", "$#,##0"),
        ("Chi phí đệm chờ khi dự báo trễ (Overpred)", "USD/sự cố", 350.0, 550.0, 800.0, "Chi phí cơ hội cầu bến do M6 đẩy dự báo", "$#,##0"),
        ("Giá trị thu hẹp 1 giờ biên tin cậy M7 (MPIW)", "USD/giờ", 3.5, 6.0, 9.5, "Tiết kiệm đệm lập lịch cầu bến khi M7 thu hẹp PI90", "$#,##0.00"),
        ("Tỷ lệ chuyển hóa giảm MAE 72-168h -> demurrage", "%", 0.06, 0.10, 0.15, "Tiết kiệm nhiên liệu / slow-steaming H3", "0.0%"),
        ("Chi phí triển khai & vận hành MLOps / năm", "USD/năm", 180000.0, 150000.0, 120000.0, "Hạ tầng Kaggle/Cloud, RTMA & tái huấn luyện", "$#,##0"),
    ]
    for i, (name, unit, c_v, b_v, o_v, note, nfmt) in enumerate(params, 8):
        ws1.cell(i, 1, name).border = b_cell
        ws1.cell(i, 2, unit).border = b_cell
        for col_i, val in [(3, c_v), (4, b_v), (5, o_v)]:
            cell = ws1.cell(i, col_i, val)
            cell.font = ft_inp
            cell.number_format = nfmt
            cell.border = b_cell
        act = ws1.cell(i, 6, f'=IF($B$4="Conservative",C{i},IF($B$4="Optimistic",E{i},D{i}))')
        act.font = ft_frm_b
        act.fill = f_inp
        act.number_format = nfmt
        act.border = b_cell
        ws1.cell(i, 7, note).border = b_cell

    # Derived section (Rows 27..31)
    ws1["A26"] = "2. ĐƠN GIÁ QUY ĐỔI TỰ ĐỘNG (DERIVED RATES)"
    ws1["A26"].font = ft_sec
    for c, h in enumerate(["Chỉ số quy đổi", "Đơn vị", "Conservative", "Base", "Optimistic", "Active Value", "Công thức"], 1):
        ws1.cell(27, c, h)
    style_hdr(ws1, 27, 7)
    derived = [
        ("Đơn giá lưu tàu bình quân gia quyền", "USD/ngày", "=C11*(1-C13)+C12*C13", "$#,##0.00", "Cargo*(1-Tanker)+Tanker*Share"),
        ("Đơn giá lưu tàu bình quân theo giờ", "USD/giờ", "=C28/24", "$#,##0.00", "Row28 / 24"),
        ("Chi phí tổ đội ILWU 1 giờ", "USD/giờ", "=C8*C9", "$#,##0.00", "Wage * Gang_Size"),
        ("Chi phí ILWU thu hồi mỗi giờ giảm MAE", "USD/giờ MAE", "=C30*C10", "$#,##0.00", "Gang_Hr * Utilization"),
    ]
    for idx, (nm, un, c_f, nfmt, note) in enumerate(derived, 28):
        ws1.cell(idx, 1, nm).border = b_cell
        ws1.cell(idx, 2, un).border = b_cell
        for ci, col_let in [(3, "C"), (4, "D"), (5, "E"), (6, "F")]:
            formula = c_f.replace("C", col_let)
            cell = ws1.cell(idx, ci, formula)
            cell.font = ft_frm_b if ci == 6 else ft_frm
            cell.number_format = nfmt
            cell.border = b_cell
        ws1.cell(idx, 7, note).border = b_cell

    # --- Sheet 2: Model_Comparison_3Seeds ---
    ws2 = wb.create_sheet("Model_Comparison_3Seeds")
    ws2["A1"] = "ĐỐI SÁNH THỰC NGHIỆM CHUẨN 3 SEEDS (SEEDS = [42, 100, 999]) & 4 TẦNG FOLD 3"
    ws2["A1"].font = ft_title

    ws2["A3"] = "1. BẢNG ĐỐI CHUẨN CÁC MÔ HÌNH ĐẠI DIỆN (TRUNG BÌNH 3 SEEDS × 3 FOLDS)"
    ws2["A3"].font = ft_sec
    h2 = ["Nhóm / Hệ thống", "Biến thể", "Mô hình", "MAE All (h)", "MAE LE_168h (h)", "LE_168h R²", "Underpred All (%)", "PICP All (%)", "MPIW All (h)", "AsymCost All"]
    for c, h in enumerate(h2, 1):
        ws2.cell(4, c, h)
    style_hdr(ws2, 4, len(h2))

    def get_r(df, var, mod):
        return df[(df["Variant"] == var) & (df["Model"] == mod)].iloc[0]

    comp_rows = [
        ("Baseline B0", "00_baseline_b0", "XGBoost", b0.loc["XGBoost"]),
        ("Baseline B0", "00_baseline_b0", "CatBoost", b0.loc["CatBoost"]),
        ("Baseline B0", "00_baseline_b0", "LightGBM", b0.loc["LightGBM"]),
        ("M6 AsymLoss", "V0c_a0.0", "CatBoost", get_r(m6, "V0c_a0.0", "CatBoost")),
        ("M6 AsymLoss", "V3_a2.5", "CatBoost", get_r(m6, "V3_a2.5", "CatBoost")),
        ("M6 AsymLoss", "V0c_a0.0", "LightGBM", get_r(m6, "V0c_a0.0", "LightGBM")),
        ("M6 AsymLoss", "V3_a2.5", "LightGBM", get_r(m6, "V3_a2.5", "LightGBM")),
        ("M7 Conformal", "M7_Global", "CatBoost", get_r(m7, "M7_Global", "CatBoost")),
        ("M7 Conformal", "M7_Adaptive", "CatBoost", get_r(m7, "M7_Adaptive", "CatBoost")),
        ("Combined C2", "C2_Plus_M4_M8", "CatBoost", get_r(comb, "C2_Plus_M4_M8", "CatBoost")),
        ("Combined C3", "C3_Full_Log1p", "XGBoost", get_r(comb, "C3_Full_Log1p", "XGBoost")),
        ("Combined C3", "C3_Full_Log1p", "CatBoost", get_r(comb, "C3_Full_Log1p", "CatBoost")),
    ]
    for r_i, (grp, var, mod, r) in enumerate(comp_rows, 5):
        vals = [
            grp,
            var,
            mod,
            float(r["MAE_hours_mean"]),
            float(r["LE168_MAE_hours_mean"]),
            float(r["LE168_R2_mean"]),
            float(r["Underprediction_pct_mean"]) / 100.0,
            float(r["PICP_90_pct_mean"]) / 100.0,
            float(r["MPIW_hours_mean"]),
            float(r["AsymCost_w2_5_mean"]),
        ]
        fmts = ["@", "@", "@", "0.0000", "0.0000", "0.0000", "0.00%", "0.00%", "#,##0.00", "#,##0.00"]
        for ci, (v, nf) in enumerate(zip(vals, fmts), 1):
            cell = ws2.cell(r_i, ci, v)
            cell.font = ft_inp if ci >= 4 else ft_frm
            cell.number_format = nf
            cell.border = b_cell

    # Summary formula row 17 & key deltas rows 18..20
    ws2.cell(17, 1, "Trung bình các cấu hình").font = ft_frm_b
    for ci, col_let in [(4, "D"), (5, "E"), (6, "F"), (7, "G"), (8, "H"), (9, "I"), (10, "J")]:
        c = ws2.cell(17, ci, f"=AVERAGE({col_let}5:{col_let}16)")
        c.font = ft_frm_b
        c.fill = f_tot
        c.border = b_tot
        c.number_format = ws2.cell(5, ci).number_format

    ws2["A19"] = "2. PHÂN RÃ MAE 4 TẦNG THỜI GIAN (FOLD 3 - SEED 42: B0 XGBOOST VS C3_FULL_LOG1P XGBOOST)"
    ws2["A19"].font = ft_sec
    h2b = ["Tầng thời gian", "B0 XGBoost MAE (h)", "C3_Full_Log1p XGBoost MAE (h)", "Giảm MAE (giờ)", "Cải thiện (%)", "B0 Within_3h (%)", "C3 Within_3h (%)"]
    for c, h in enumerate(h2b, 1):
        ws2.cell(20, c, h)
    style_hdr(ws2, 20, len(h2b))
    hz_b0x = hz[(hz["Variant"] == "00_Baseline") & (hz["Model"] == "XGBoost")].set_index("Horizon")
    for idx, hname in enumerate(["H1_LE_24h", "H2_24_72h", "H3_72_168h", "H4_GT_168h"], 21):
        ws2.cell(idx, 1, hname).border = b_cell
        ws2.cell(idx, 2, float(hz_b0x.loc[hname, "MAE"])).number_format = "0.0000"
        ws2.cell(idx, 2).font = ft_inp
        ws2.cell(idx, 2).border = b_cell
        ws2.cell(idx, 3, float(hz_c3.loc[hname, "MAE"])).number_format = "0.0000"
        ws2.cell(idx, 3).font = ft_inp
        ws2.cell(idx, 3).border = b_cell
        ws2.cell(idx, 4, f"=B{idx}-C{idx}").number_format = "0.0000"
        ws2.cell(idx, 4).font = ft_frm_b
        ws2.cell(idx, 4).border = b_cell
        ws2.cell(idx, 5, f"=IF(B{idx}=0,0,D{idx}/B{idx})").number_format = "0.00%"
        ws2.cell(idx, 5).border = b_cell
        ws2.cell(idx, 6, float(hz_b0x.loc[hname, "Within_3h_pct"]) / 100.0).number_format = "0.00%"
        ws2.cell(idx, 6).font = ft_inp
        ws2.cell(idx, 6).border = b_cell
        ws2.cell(idx, 7, float(hz_c3.loc[hname, "Within_3h_pct"]) / 100.0).number_format = "0.00%"
        ws2.cell(idx, 7).font = ft_inp
        ws2.cell(idx, 7).border = b_cell

    # --- Sheet 3: ROI_Business_Value ---
    ws3 = wb.create_sheet("ROI_Business_Value")
    ws3["A1"] = "QUY ĐỔI GIÁ TRỊ KINH TẾ & ROI HÀNG NĂM (HỆ THỐNG ENGINE V2.1 - 3 SEEDS)"
    ws3["A1"].font = ft_title
    ws3["A2"] = "Liên kết 100% bằng công thức động tới Assumptions_Inputs & Model_Comparison_3Seeds."

    h3 = ["Đòn bẩy giá trị (Value Lever)", "Cơ cấu áp dụng", "Chênh lệch kỹ thuật", "Số lượt hưởng lợi/năm", "Đơn giá quy đổi", "Giá trị kinh tế gộp (USD/năm)"]
    for c, h in enumerate(h3, 1):
        ws3.cell(4, c, h)
    style_hdr(ws3, 4, len(h3))

    levers = [
        (
            "1a. C3 XGBoost: Giảm chờ nhân công ILWU (<24h)",
            "Cận cảng H1 (<=24h)",
            "=Model_Comparison_3Seeds!D21",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15*Assumptions_Inputs!F16",
            "=Assumptions_Inputs!F31",
            "=C5*D5*E5",
            "0.0000",
        ),
        (
            "1b. C3 XGBoost: Giảm chờ hoa tiêu/tàu lai (<24h)",
            "Cận cảng H1 (<=24h)",
            "=Model_Comparison_3Seeds!D21",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15*Assumptions_Inputs!F16",
            "=Assumptions_Inputs!F19*0.15",
            "=C6*D6*E6",
            "0.0000",
        ),
        (
            "1c. C3 XGBoost: Tối ưu ca trực STS (24-72h)",
            "Duyên hải H2 (24-72h)",
            "=Model_Comparison_3Seeds!D22",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15*Assumptions_Inputs!F17",
            "=Assumptions_Inputs!F31",
            "=C7*D7*E7",
            "0.0000",
        ),
        (
            "1d. C3 XGBoost: Slow-steaming giảm demurrage (72-168h)",
            "Ngoài khơi H3 (72-168h)",
            "=Model_Comparison_3Seeds!D23",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15*Assumptions_Inputs!F18",
            "=Assumptions_Inputs!F29*Assumptions_Inputs!F23",
            "=C8*D8*E8",
            "0.0000",
        ),
        (
            "2. M6 V3_a2.5 CatBoost: Giảm rủi ro trễ cầu (Net Underpred)",
            "Giảm % Underpred vs V0c",
            "=Model_Comparison_3Seeds!G8-Model_Comparison_3Seeds!G9",
            "=Assumptions_Inputs!F14",
            "=Assumptions_Inputs!F20-Assumptions_Inputs!F21",
            "=C9*D9*E9",
            "0.00%",
        ),
        (
            "3. M7_Adaptive CatBoost: Thu hẹp đệm tin cậy PI90 (MPIW)",
            "Thu hẹp MPIW trên LE_168h",
            "=Model_Comparison_3Seeds!I12-Model_Comparison_3Seeds!I13",
            "=Assumptions_Inputs!F14*Assumptions_Inputs!F15",
            "=Assumptions_Inputs!F22",
            "=C10*D10*E10",
            "#,##0.00",
        ),
    ]
    for ri, (nm, scope, dfrm, nfrm, rfrm, vfrm, cfmt) in enumerate(levers, 5):
        ws3.cell(ri, 1, nm).border = b_cell
        ws3.cell(ri, 2, scope).border = b_cell
        c3 = ws3.cell(ri, 3, dfrm)
        c3.font = ft_lnk
        c3.number_format = cfmt
        c3.border = b_cell
        c4 = ws3.cell(ri, 4, nfrm)
        c4.font = ft_lnk
        c4.number_format = "#,##0"
        c4.border = b_cell
        c5 = ws3.cell(ri, 5, rfrm)
        c5.font = ft_lnk
        c5.number_format = "$#,##0.00"
        c5.border = b_cell
        c6 = ws3.cell(ri, 6, vfrm)
        c6.font = ft_frm_b
        c6.number_format = "$#,##0"
        c6.border = b_cell

    summary_rows = [
        ("TỔNG GIÁ TRỊ KINH TẾ GỘP / NĂM (Gross Benefit)", "=SUM(F5:F10)", "$#,##0", f_tot, b_cell),
        ("CHI PHÍ TRIỂN KHAI & VẬN HÀNH MLOPS / NĂM", "=Assumptions_Inputs!F24", "$#,##0", None, b_cell),
        ("LỢI ÍCH RÒNG HÀNG NĂM (Net Benefit)", "=F11-F12", "$#,##0", f_tot, b_tot),
        ("TỶ SUẤT HOÀN VỐN ROI (%)", "=IF(F12=0,0,F13/F12)", "0.00%", None, b_cell),
        ("THỜI GIAN HOÀN VỐN (Tháng)", "=IF(F11=0,0,12*F12/F11)", "0.00", None, b_cell),
    ]
    for ri, (lbl, frm, nf, fill_s, brd) in enumerate(summary_rows, 11):
        ws3.cell(ri, 1, lbl).font = ft_frm_b
        ws3.cell(ri, 1).border = brd
        for ci in range(2, 6):
            ws3.cell(ri, ci).border = brd
        cell = ws3.cell(ri, 6, frm)
        cell.font = ft_frm_b
        cell.number_format = nf
        cell.border = brd
        if fill_s:
            cell.fill = fill_s
            ws3.cell(ri, 1).fill = fill_s

    chart = BarChart()
    chart.title = "Đóng góp Giá trị Kinh tế theo Đòn bẩy (USD/năm)"
    chart.y_axis.title = "USD / năm"
    data_ref = Reference(ws3, min_col=6, min_row=4, max_row=10)
    cats_ref = Reference(ws3, min_col=1, min_row=5, max_row=10)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.legend = None
    chart.height = 10
    chart.width = 18
    ws3.add_chart(chart, "A17")

    # --- Sheet 4: Sensitivity_Analysis ---
    ws4 = wb.create_sheet("Sensitivity_Analysis")
    ws4["A1"] = "PHÂN TÍCH ĐỘ NHẠY ROI THEO QUY MÔ CẢNG (LƯỢT/NĂM) VÀ HỆ SỐ HIỆU DỤNG"
    ws4["A1"].font = ft_title
    ws4["A2"] = "Mọi ô đều tính bằng công thức tham chiếu trực tiếp sang ROI_Business_Value & Assumptions_Inputs."

    h4 = ["Quy mô lượt tàu / năm", "Gross Benefit (Base)", "MLOps Cost / năm", "Net Benefit (Base)", "ROI Base (%)", "Payback (Tháng)", "Net Conservative (-35% Gross)", "Net Optimistic (+35% Gross)"]
    for c, h in enumerate(h4, 1):
        ws4.cell(4, c, h)
    style_hdr(ws4, 4, len(h4))
    scales = [1200, 1800, 2400, 3200, 4000]
    for idx, sc in enumerate(scales, 5):
        ws4.cell(idx, 1, sc).number_format = "#,##0"
        ws4.cell(idx, 1).font = ft_inp
        ws4.cell(idx, 1).border = b_cell
        ws4.cell(idx, 2, f"=ROI_Business_Value!$F$11*(A{idx}/Assumptions_Inputs!$F$14)").number_format = "$#,##0"
        ws4.cell(idx, 2).border = b_cell
        ws4.cell(idx, 3, "=Assumptions_Inputs!$F$24").number_format = "$#,##0"
        ws4.cell(idx, 3).border = b_cell
        ws4.cell(idx, 4, f"=B{idx}-C{idx}").number_format = "$#,##0"
        ws4.cell(idx, 4).font = ft_frm_b
        ws4.cell(idx, 4).border = b_cell
        ws4.cell(idx, 5, f"=IF(C{idx}=0,0,D{idx}/C{idx})").number_format = "0.00%"
        ws4.cell(idx, 5).font = ft_frm_b
        ws4.cell(idx, 5).border = b_cell
        ws4.cell(idx, 6, f"=IF(B{idx}=0,0,12*C{idx}/B{idx})").number_format = "0.00"
        ws4.cell(idx, 6).border = b_cell
        ws4.cell(idx, 7, f"=B{idx}*0.65-C{idx}").number_format = "$#,##0"
        ws4.cell(idx, 7).border = b_cell
        ws4.cell(idx, 8, f"=B{idx}*1.35-C{idx}").number_format = "$#,##0"
        ws4.cell(idx, 8).border = b_cell

    # --- Sheet 5: Data_Provenance_Notes ---
    ws5 = wb.create_sheet("Data_Provenance_Notes")
    ws5["A1"] = "NGUỒN GỐC SỐ LIỆU & QUY CHUẨN TÁI LẬP 3 SEEDS (ENGINE V2.1)"
    ws5["A1"].font = ft_title
    notes = [
        ("Giao thức thực nghiệm", "Engine v2.1 (Zero Leakage): 3 Seeds [42, 100, 999] x 3 Expanding Folds, tách 80/10/10 theo trip_id."),
        ("Số lượng notebook Kaggle", "49/49 notebook hoàn tất, đối chiếu parity 2,268 lượt trong parity_audit_cpu_vs_gpu_3seeds.csv."),
        ("Nguồn số liệu mô hình", "05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/ & 10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/."),
        ("Nguồn phân tầng 4 nhóm Fold 3", "11_Phan_Tich_Bo_Sung_3Seeds/time_group_4horizons_fold3_seed42.csv (N = 3,477,993 cho C3_XGBoost)."),
        ("Chuẩn mực kinh tế cảng", "ILWU-PMA Wage $56.85/h, Cargo Charter $15.8k-$35k/ngày, Tanker VLCC tới $90.5k/ngày."),
    ]
    for r_i, (k, v) in enumerate(notes, 3):
        ws5.cell(r_i, 1, k).font = ft_frm_b
        ws5.cell(r_i, 1).border = b_cell
        ws5.cell(r_i, 2, v).border = b_cell

    for ws in wb.worksheets:
        ws.views.sheetView[0].showGridLines = True
        for col in ws.columns:
            max_l = max((len(str(c.value or "")) for c in col if not str(c.value or "").startswith("=")), default=12)
            ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_l + 4, 14), 48)

    ROI_DEST_11.parent.mkdir(parents=True, exist_ok=True)
    ROI_DEST_TV06.parent.mkdir(parents=True, exist_ok=True)
    wb.save(ROI_DEST_11)
    shutil.copy2(ROI_DEST_11, ROI_DEST_TV06)


def main() -> int:
    """Sinh tron bo 6 bieu do 3-seed va Workbook ROI."""
    make_fig1_architecture()
    make_fig2_b0_stratified()
    make_fig3_ablation_deltas()
    make_fig4_m6_m7()
    make_fig5_and_fig6_fold3()
    print("[OK] Generated 6 PNG + 6 PDF charts (300 DPI) in 11_ and TV04")
    build_roi_workbook()
    print("[OK] Generated Maritime_Logistics_ROI_Model_3Seeds.xlsx & TV06 copy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
