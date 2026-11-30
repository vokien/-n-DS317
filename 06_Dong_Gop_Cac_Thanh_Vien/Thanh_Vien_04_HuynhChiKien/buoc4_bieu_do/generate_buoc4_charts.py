"""Generate Bước 4 publication-grade Engine v2 charts (PNG >= 300 DPI + PDF).

Outputs saved to:
    06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# =============================================================================
# PATHS & GLOBAL STYLE
# =============================================================================
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[2]
R1_DIR = REPO_ROOT / '05_Output_Cac_Notebook' / '07_Runner_Song_Song_1_Baseline_M1_M2_M3' / 'results'
R2_DIR = REPO_ROOT / '05_Output_Cac_Notebook' / '08_Runner_Song_Song_2_M4_M5_M6_M7' / 'results'
OUT_DIR = SCRIPT_DIR

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 10,
    'axes.titlesize': 11.5,
    'axes.titleweight': 'bold',
    'axes.labelsize': 10,
    'axes.edgecolor': '#334155',
    'axes.linewidth': 0.9,
    'xtick.color': '#1E293B',
    'ytick.color': '#1E293B',
    'text.color': '#0F172A',
    'savefig.dpi': 300,
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
})

MODEL_ORDER = ['Bi-LSTM', 'XGBoost', 'ST-GNN', 'CatBoost', 'LightGBM', 'TFT', 'PatchTST']
MODEL_FAMILY_COLOR = {
    'LightGBM': '#1D4ED8',  # GBDT blue
    'XGBoost':  '#2563EB',
    'CatBoost': '#3B82F6',
    'Bi-LSTM':  '#0F766E',  # DL teal
    'ST-GNN':   '#0D9488',
    'TFT':      '#14B8A6',
    'PatchTST': '#2DD4BF',
}


def save_fig(fig: plt.Figure, stem: str) -> None:
    png_path = OUT_DIR / f'{stem}.png'
    pdf_path = OUT_DIR / f'{stem}.pdf'
    fig.savefig(png_path, dpi=300, bbox_inches='tight', facecolor='white')
    fig.savefig(pdf_path, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'[SAVED] {png_path.name} ({png_path.stat().st_size:,} bytes) & {pdf_path.name}')


# =============================================================================
# FIGURE 1: ENGINE V2 ARCHITECTURE DIAGRAM (2-PASS ROLLING STREAM + ENGINE V2)
# =============================================================================
def draw_box(ax, x, y, w, h, title, body, fc, ec, title_color='#0F172A', ls='-', lw=1.4):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle='round,pad=0.012,rounding_size=0.015',
        facecolor=fc, edgecolor=ec, linestyle=ls, linewidth=lw,
        transform=ax.transAxes, zorder=2
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2, y + h - 0.022, title,
        ha='center', va='top', fontsize=9.2, fontweight='bold',
        color=title_color, transform=ax.transAxes, zorder=3
    )
    ax.text(
        x + w / 2, y + h / 2 - 0.014, body,
        ha='center', va='center', fontsize=8.0, color='#1E293B',
        linespacing=1.28, transform=ax.transAxes, zorder=3
    )


def draw_arrow(ax, x1, y1, x2, y2, color='#334155', ls='-', lw=1.5, rad=0.0):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle='-|>,head_length=6,head_width=3.5',
        connectionstyle=f'arc3,rad={rad}',
        color=color, linestyle=ls, linewidth=lw,
        transform=ax.transAxes, zorder=4
    )
    ax.add_patch(arr)


def make_fig1_architecture() -> None:
    fig, ax = plt.subplots(figsize=(14.4, 8.8))
    ax.set_axis_off()

    # Title
    ax.text(
        0.50, 0.98,
        'Kiến trúc Hệ thống Dự báo ETA Hàng hải - Engine v2 (2-Pass Rolling Stream)',
        ha='center', va='top', fontsize=13.5, fontweight='bold', color='#0F172A',
        transform=ax.transAxes
    )
    ax.text(
        0.50, 0.948,
        'Nguồn thiết kế: DS317_01_Pipeline_Tien_Xu_Ly_Du_Lieu.ipynb & DS317_Runner_Song_Song_1/2 (Zero Data Leakage)',
        ha='center', va='top', fontsize=8.8, color='#475569', transform=ax.transAxes
    )

    # Stage background bands (generous vertical margins so headers never touch boxes or arrows)
    bands = [
        (0.015, 0.625, 0.97, 0.295, '#F0F9FF', '#BAE6FD', 'GIAI ĐOẠN 1: TIỀN XỬ LÝ BIG DATA 2-PASS ROLLING STREAM (NOAA AIS 2025 - 365 NGÀY)'),
        (0.015, 0.255, 0.97, 0.330, '#F8FAFC', '#CBD5E1', 'GIAI ĐOẠN 2: LÕI HUẤN LUYỆN & ĐÁNH GIÁ ENGINE V2 (RUNNER 1: B0, M1-M3 | RUNNER 2: M4-M7)'),
        (0.015, 0.020, 0.97, 0.195, '#FFFBEB', '#FDE68A', 'GIAI ĐOẠN 3: DỰ BÁO ETA ĐẦU RA & ĐIỂM KẾT NỐI DỰ KIẾN BI DASHBOARD'),
    ]
    for bx, by, bw, bh, fc, ec, label in bands:
        rect = FancyBboxPatch(
            (bx, by), bw, bh, boxstyle='round,pad=0.005,rounding_size=0.01',
            facecolor=fc, edgecolor=ec, linewidth=1.2, transform=ax.transAxes, zorder=1
        )
        ax.add_patch(rect)
        ax.text(
            bx + 0.012, by + bh - 0.010, label,
            ha='left', va='top', fontsize=8.5, fontweight='bold', color='#1E3A8A',
            transform=ax.transAxes, zorder=2
        )

    # Row 1: Stage 1 boxes
    draw_box(
        ax, 0.03, 0.648, 0.19, 0.222,
        'Dữ liệu Thô NOAA AIS',
        '365 tệp .csv.zst (2025)\n320.78M bản ghi pre-split\nCargo (70-79) & Tanker (80-89)\nVùng biển Hoa Kỳ',
        '#FFFFFF', '#0284C7'
    )
    draw_box(
        ax, 0.255, 0.758, 0.23, 0.112,
        'Pass 1: Quét Buộc bến',
        'status == 5.0 & sog < 0.5 kn, 30min\nTách call_id -> ata_catalog.parquet\n(ata_time, atd_prev, berth_lon/lat)',
        '#E0F2FE', '#0369A1'
    )
    draw_box(
        ax, 0.255, 0.645, 0.23, 0.092,
        'Pass 2: Gắn nhãn Xuôi',
        'merge_asof(direction="forward")\nTarget_Hours = (ata_time - t_obs)/3600',
        '#E0F2FE', '#0369A1'
    )
    draw_box(
        ax, 0.525, 0.648, 0.21, 0.222,
        'Pre-Split 4 Quý Thuần túy',
        'Tách Q1_PURE .. Q4_PURE\nLoại 100% Crossing Trips\n(giao điểm trip_id = 0)\nFit điền khuyết tĩnh chỉ trên Q1',
        '#FFFFFF', '#0284C7'
    )
    draw_box(
        ax, 0.77, 0.648, 0.195, 0.222,
        'Kho Parquet 4 Quý',
        '03_ban_tien_xu_ly_27_thuoc_tinh\nq1.parquet (đã điền khuyết)\nq2..q4.parquet (giữ NaN gốc)\n+ RTMA 2025 Sidecar (12 biến)',
        '#DBEAFE', '#1D4ED8'
    )

    draw_arrow(ax, 0.22, 0.80, 0.255, 0.812, '#0369A1')
    draw_arrow(ax, 0.22, 0.695, 0.255, 0.69, '#0369A1')
    draw_arrow(ax, 0.37, 0.758, 0.37, 0.737, '#0369A1')
    draw_arrow(ax, 0.485, 0.69, 0.525, 0.745, '#0369A1')
    draw_arrow(ax, 0.735, 0.758, 0.77, 0.758, '#1D4ED8')

    # Row 2: Stage 2 boxes (Engine v2)
    draw_box(
        ax, 0.03, 0.275, 0.20, 0.260,
        'Expanding Window 3 Folds',
        'Fold 1: Q1 -> Q2\nFold 2: Q1+Q2 -> Q3\nFold 3: Q1+Q2+Q3 -> Q4\n(2,500 trips/quý, seed=42)\nDual InnerVal (15% trip):\nValClean (Early Stop) |\nValCal thô (M7 Conformal)',
        '#FFFFFF', '#334155'
    )
    draw_box(
        ax, 0.265, 0.275, 0.23, 0.260,
        'Chuỗi Module Ablation M1-M6',
        'Cố định 6 module (B0), bật 1:\nM1: Lọc bước nhảy AIS (m1_a/b)\nM2: Điền khuyết (fit trên Fit)\nM3: Đặc trưng hàng hải (+20)\nM4: Thời tiết RTMA (+12)\nM5: Chọn lọc MI & log1p(y)\nM6: Asymmetric Loss (e < 0)',
        '#EEF2FF', '#4338CA'
    )
    draw_box(
        ax, 0.53, 0.275, 0.21, 0.260,
        '7 Mô hình Engine v2',
        'GBDT (dạng bảng):\n- LightGBM, XGBoost, CatBoost\n\nDeep Learning (cửa sổ nhân quả):\n- Bi-LSTM, PatchTST\n- TFT, ST-GNN (v2 patched)',
        '#ECFDF5', '#047857'
    )
    draw_box(
        ax, 0.775, 0.275, 0.19, 0.260,
        'M7 Conformal & Đánh giá',
        'Hiệu chuẩn trên ValCal thô:\n8 cụm (4 chặng NM x 2 loại tàu)\nĐánh giá 3 tầng:\n- All (100%)\n- LE_168h (78.61%)\n- GT_168h (21.39%)\nXuất CSV + Meta + Weights',
        '#F0FDFA', '#0F766E'
    )

    # Connector Stage 1 -> Stage 2 routed cleanly in the gap between bands (y=0.605)
    ax.plot([0.867, 0.867], [0.648, 0.605], color='#1D4ED8', lw=1.6, transform=ax.transAxes, zorder=3)
    ax.plot([0.08, 0.867], [0.605, 0.605], color='#1D4ED8', lw=1.6, transform=ax.transAxes, zorder=3)
    draw_arrow(ax, 0.08, 0.605, 0.08, 0.535, '#1D4ED8', lw=1.6)

    draw_arrow(ax, 0.23, 0.405, 0.265, 0.405, '#334155')
    draw_arrow(ax, 0.495, 0.405, 0.53, 0.405, '#4338CA')
    draw_arrow(ax, 0.74, 0.405, 0.775, 0.405, '#047857')

    # Row 3: Stage 3 boxes (plenty of headroom under Stage 3 band title)
    draw_box(
        ax, 0.03, 0.038, 0.435, 0.132,
        'Đầu ra Dự báo ETA & Hiện vật Đã Xác minh',
        'Quy đổi mốc cập bến:  ETA_hat = base_date_time (UTC) + y_hat (giờ)\nKhoảng tin cậy 90% (M7):  [t_obs + Lower_90, t_obs + Upper_90]\nHiện vật có sẵn: 84 tệp CSV kết quả + 548 tệp parameters/*_meta.json',
        '#FFFFFF', '#B45309'
    )
    draw_box(
        ax, 0.54, 0.038, 0.425, 0.132,
        'BI Dashboard & Web Demo Streamlit (KẾT NỐI DỰ KIẾN)',
        'Trạng thái: CHƯA XÁC MINH TÍCH HỢP (chưa có app.py & zip weights cục bộ)\nDự kiến nạp: Trọng số Engine v2 + meta.json + demo_sample_3000.parquet\nChức năng dự kiến: DAMA, dự báo ETA & phân bổ cầu bến 3 nhóm chân trời',
        '#FEF3C7', '#D97706', title_color='#92400E', ls='--', lw=1.6
    )

    # Connector Stage 2 -> Stage 3 routed cleanly in the gap between bands (y=0.235)
    ax.plot([0.87, 0.87], [0.275, 0.235], color='#0F766E', lw=1.6, transform=ax.transAxes, zorder=3)
    ax.plot([0.245, 0.87], [0.235, 0.235], color='#0F766E', lw=1.6, transform=ax.transAxes, zorder=3)
    draw_arrow(ax, 0.245, 0.235, 0.245, 0.170, '#0F766E', lw=1.6)
    draw_arrow(ax, 0.465, 0.104, 0.54, 0.104, '#D97706', ls='--', lw=1.8)
    ax.text(
        0.502, 0.118, 'Dự kiến', ha='center', va='bottom',
        fontsize=7.8, fontweight='bold', color='#B45309', transform=ax.transAxes
    )

    save_fig(fig, 'fig1_engine_v2_architecture')


# =============================================================================
# FIGURE 2: B0 7-MODEL COMPARISON ACROSS ALL / LE_168h / GT_168h
# =============================================================================
def make_fig2_b0_stratified() -> None:
    df_b0 = pd.read_csv(R1_DIR / '00_baseline_b0_summary.csv').set_index('Model').loc[MODEL_ORDER]
    print('\n=== FIG 2 DATA (00_baseline_b0_summary.csv) ===')
    print(df_b0[['MAE_hours', 'LE168_MAE_hours', 'GT168_MAE_hours']].to_string())

    strata_cfg = [
        ('MAE_hours', 'Tầng All (Toàn cục - 100%)', (112.0, 115.6), 'Thang trục: 112.0 - 115.6 giờ'),
        ('LE168_MAE_hours', 'Tầng LE_168h (y <= 168h - 78.61%)', (23.0, 25.5), 'Thang trục: 23.0 - 25.5 giờ'),
        ('GT168_MAE_hours', 'Tầng GT_168h (y > 168h - 21.39%)', (435.0, 452.5), 'Thang trục: 435.0 - 452.5 giờ'),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.2), sharey=True)
    y_pos = np.arange(len(MODEL_ORDER))
    colors = [MODEL_FAMILY_COLOR[m] for m in MODEL_ORDER]

    for ax, (col, title, xlim, scale_note) in zip(axes, strata_cfg):
        vals = df_b0[col].to_numpy(dtype=float)
        best_idx = int(np.argmin(vals))
        bars = ax.barh(y_pos, vals, color=colors, edgecolor='#1E293B', linewidth=0.7, height=0.62)
        bars[best_idx].set_edgecolor('#B91C1C')
        bars[best_idx].set_linewidth(2.0)

        ax.set_xlim(xlim)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(MODEL_ORDER, fontsize=9.8, fontweight='bold')
        ax.invert_yaxis()
        ax.set_xlabel(f'MAE trung bình 3 fold (giờ) | {scale_note}', fontsize=9.0)
        ax.set_title(title, fontsize=10.8, pad=10)
        ax.grid(axis='x', linestyle='--', alpha=0.45, color='#94A3B8')
        ax.set_axisbelow(True)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        span = xlim[1] - xlim[0]
        for i, v in enumerate(vals):
            fw = 'bold' if i == best_idx else 'normal'
            tc = '#B91C1C' if i == best_idx else '#0F172A'
            suffix = ' *' if i == best_idx else ''
            ax.text(v + span * 0.018, i, f'{v:.2f}h{suffix}', va='center', ha='left', fontsize=8.8, fontweight=fw, color=tc)

    # Legend for model families + best highlight
    from matplotlib.patches import Patch
    legend_handles = [
        Patch(facecolor='#2563EB', edgecolor='#1E293B', label='Nhóm GBDT (XGBoost, CatBoost, LightGBM)'),
        Patch(facecolor='#0D9488', edgecolor='#1E293B', label='Nhóm Deep Learning (Bi-LSTM, ST-GNN, TFT, PatchTST)'),
        Patch(facecolor='white', edgecolor='#B91C1C', linewidth=2.0, label='(*) Mô hình có MAE thấp nhất trong từng tầng'),
    ]
    fig.legend(
        handles=legend_handles, loc='lower center', ncol=3, frameon=True,
        facecolor='#F8FAFC', edgecolor='#CBD5E1', fontsize=8.8, bbox_to_anchor=(0.5, -0.02)
    )
    fig.suptitle(
        'So sánh MAE của 7 Mô hình ở Cấu hình Baseline B0 theo 3 Tầng Chân trời (Engine v2)',
        fontsize=13.0, fontweight='bold', y=1.02
    )
    fig.text(
        0.5, 0.96,
        'Tổng hợp: Trung bình số học không trọng số 3 fold (Q2, Q3, Q4) | Lưu ý: Trục hoành mỗi ô được phóng lớn (không bắt đầu từ 0) để thể hiện rõ khác biệt',
        ha='center', fontsize=8.8, color='#475569'
    )
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    save_fig(fig, 'fig2_b0_7models_stratified')


# =============================================================================
# FIGURE 3: DELTA ABLATION M1-M7 (ALL & LE_168h, SEPARATING M1 EVAL & COMMON ROWS)
# =============================================================================
def make_fig3_delta_ablation() -> None:
    r1 = pd.read_csv(R1_DIR / 'runner1_master_summary.csv')
    r2 = pd.read_csv(R2_DIR / 'runner2_master_summary.csv')
    cm = pd.read_csv(R1_DIR / 'm1_common_rows_comparison.csv')
    all_df = pd.concat([r1, r2], ignore_index=True)

    b0 = all_df[all_df['Experiment'] == '00_Baseline'].set_index('Model')

    def best_rep(exp_name: str, mae_col: str):
        sub = all_df[all_df['Experiment'] == exp_name].copy()
        sub['B0_MAE'] = sub['Model'].map(b0[mae_col])
        sub['Delta'] = sub[mae_col] - sub['B0_MAE']
        best = sub.loc[sub['Delta'].idxmin()]
        return best['Variant'], best['Model'], float(best['Delta']), float(best[mae_col]), float(best['B0_MAE'])

    # M1 Common Rows 3-fold mean
    cm_g = cm.groupby(['Variant', 'Model'], as_index=False).agg(
        Delta_All=('Delta_MAE_Common_hours', 'mean'),
        Delta_LE=('LE168_Delta_MAE_Common_hours', 'mean'),
    )

    def build_panel_rows(mae_col: str, cm_col: str):
        rows = []
        # M1 Eval
        v, m, d, vm, bm = best_rep('M1_Outlier', mae_col)
        rows.append((f'M1 (Eval)\n{v} ({m})', d, '#0284C7', f'M1_Eval|{v}|{m}|{bm:.4f}->{vm:.4f}'))
        # M1 Common Rows (kept strictly separate)
        cm_best = cm_g.loc[cm_g[cm_col].idxmin()]
        rows.append((
            f'M1 (Common Rows)\n{cm_best["Variant"]} ({cm_best["Model"]})',
            float(cm_best[cm_col]), '#0369A1',
            f'M1_Common|{cm_best["Variant"]}|{cm_best["Model"]}|delta={cm_best[cm_col]:.4f}'
        ))
        # M2..M6
        palette = {
            'M2_Impute': '#0D9488',
            'M3_Features': '#16A34A',
            'M4_RTMA': '#2563EB',
            'M5_Selection': '#7C3AED',
            'M6_AsymLoss': '#EA580C',
        }
        labels = {
            'M2_Impute': 'M2 (Điền khuyết)',
            'M3_Features': 'M3 (Đặc trưng)',
            'M4_RTMA': 'M4 (Thời tiết RTMA)',
            'M5_Selection': 'M5 (MI + log1p)',
            'M6_AsymLoss': 'M6 (AsymLoss vs B0)',
        }
        for exp in ['M2_Impute', 'M3_Features', 'M4_RTMA', 'M5_Selection', 'M6_AsymLoss']:
            v, m, d, vm, bm = best_rep(exp, mae_col)
            rows.append((f'{labels[exp]}\n{v} ({m})', d, palette[exp], f'{exp}|{v}|{m}|{bm:.4f}->{vm:.4f}'))
        # M7: point prediction unchanged vs B0
        rows.append(('M7 (Conformal)\nM7_Adaptive (7 mô hình)', 0.0, '#64748B', 'M7|M7_Adaptive|All 7 models|Delta_MAE=0.0000'))
        return rows

    rows_all = build_panel_rows('MAE_hours', 'Delta_All')
    rows_le = build_panel_rows('LE168_MAE_hours', 'Delta_LE')

    print('\n=== FIG 3 DATA: ALL ===')
    for lbl, d, _, info in rows_all:
        print(f'  {info:52s} | Delta_MAE = {d:+.4f}h')
    print('\n=== FIG 3 DATA: LE_168h ===')
    for lbl, d, _, info in rows_le:
        print(f'  {info:52s} | Delta_MAE = {d:+.4f}h')

    fig, axes = plt.subplots(1, 2, figsize=(15.5, 6.4))
    panel_specs = [
        (axes[0], rows_all, 'Tầng All (Toàn cục - 100%)', (-4.65, 1.25)),
        (axes[1], rows_le, 'Tầng LE_168h (y <= 168h - 78.61%)', (-4.15, 1.25)),
    ]

    for ax, rlist, title, xlim in panel_specs:
        y_pos = np.arange(len(rlist))
        labels_y = [r[0] for r in rlist]
        vals = [r[1] for r in rlist]
        cols = [r[2] for r in rlist]

        ax.axvline(0.0, color='#0F172A', linewidth=1.1, linestyle='-')
        bars = ax.barh(y_pos, vals, color=cols, edgecolor='#1E293B', linewidth=0.7, height=0.62)
        # Hatch M1 Common Rows bar to visually emphasize it is a separate comparison protocol
        bars[1].set_hatch('//')
        bars[1].set_edgecolor('#0F172A')

        ax.set_xlim(xlim)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(labels_y, fontsize=8.6)
        ax.invert_yaxis()
        ax.set_xlabel('Delta MAE = MAE(Biến thể) - MAE(B0) (giờ; âm là giảm sai số)', fontsize=9.3)
        ax.set_title(title, fontsize=11.0, pad=10)
        ax.grid(axis='x', linestyle='--', alpha=0.45, color='#94A3B8')
        ax.set_axisbelow(True)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        for i, v in enumerate(vals):
            if v < 0:
                ax.text(v - 0.08, i, f'{v:+.4f}h', va='center', ha='right', fontsize=8.6, fontweight='bold', color='#0F172A')
            elif v > 0:
                ax.text(v + 0.08, i, f'{v:+.4f}h', va='center', ha='left', fontsize=8.6, fontweight='bold', color='#B91C1C')
            else:
                ax.text(0.08, i, '0.0000h (không đổi điểm)', va='center', ha='left', fontsize=8.1, color='#475569')

    fig.suptitle(
        'Delta Ablation M1-M7 so với Baseline B0 (Biến thể - Mô hình đại diện tốt nhất từng tầng)',
        fontsize=12.8, fontweight='bold', y=1.01
    )
    fig.text(
        0.5, 0.955,
        'Tiêu chí chọn đại diện: Cặp (Biến thể, Mô hình) có Delta MAE âm nhất (giảm MAE mạnh nhất) trên cùng mô hình B0, trung bình 3 fold | M1 Eval và M1 Common Rows (sọc chéo) tách riêng',
        ha='center', fontsize=8.4, color='#475569'
    )
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    save_fig(fig, 'fig3_delta_ablation_m1_m7')


# =============================================================================
# FIGURE 4: SPECIALIZED METRICS FOR M6 (AsymCost & Underprediction) & M7 (MPIW & PICP_90)
# =============================================================================
def make_fig4_m6_m7_specialized() -> None:
    r1 = pd.read_csv(R1_DIR / 'runner1_master_summary.csv')
    r2 = pd.read_csv(R2_DIR / 'runner2_master_summary.csv')
    b0 = r1[r1['Experiment'] == '00_Baseline'].set_index('Model')
    m6 = r2[r2['Experiment'] == 'M6_AsymLoss'].copy()
    m7 = r2[r2['Experiment'] == 'M7_Intervals'].set_index('Model')

    alpha_map = {'V0c': 0.0, 'A0.5': 0.5, 'V1': 1.0, 'V2': 1.5, 'A2.0': 2.0, 'V3': 2.5}
    m6['alpha'] = m6['Variant'].map(alpha_map)
    alphas = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]
    alpha_ticks = ['V0c\n(0.0)', 'A0.5\n(0.5)', 'V1\n(1.0)', 'V2\n(1.5)', 'A2.0\n(2.0)', 'V3\n(2.5)']

    m6_models = [
        ('ST-GNN', '#0D9488', 'o', '-'),
        ('TFT', '#2563EB', 's', '-'),
        ('LightGBM', '#16A34A', '^', '-'),
        ('XGBoost', '#7C3AED', 'D', '-'),
        ('Bi-LSTM', '#64748B', 'v', '-.'),
        ('CatBoost', '#DC2626', 'X', '--'),  # Expectile opposite behavior highlighted
    ]

    print('\n=== FIG 4 DATA: M6 V0c vs V3 ===')
    for m, _, _, _ in m6_models:
        sub = m6[m6['Model'] == m].set_index('Variant')
        print(f'  {m:8s} | AsymCost: V0c={sub.loc["V0c","AsymCost_w2_5"]:.1f} -> V3={sub.loc["V3","AsymCost_w2_5"]:.1f} | Under%: V0c={sub.loc["V0c","Underprediction_pct"]:.2f}% -> V3={sub.loc["V3","Underprediction_pct"]:.2f}%')

    print('\n=== FIG 4 DATA: M7 vs B0 ===')
    for m in MODEL_ORDER:
        print(f'  {m:8s} | MPIW_All: B0={b0.loc[m,"MPIW_hours"]:.2f} -> M7={m7.loc[m,"MPIW_hours"]:.2f} | PICP_GT168: B0={b0.loc[m,"GT168_PICP_90_pct"]:.2f}% -> M7={m7.loc[m,"GT168_PICP_90_pct"]:.2f}%')

    fig, axes = plt.subplots(2, 2, figsize=(15.0, 10.2))

    # Panel A: M6 AsymCost_w2_5 (in thousands)
    ax = axes[0, 0]
    for m, col, mk, ls in m6_models:
        sub = m6[m6['Model'] == m].sort_values('alpha')
        lbl = f'{m} (Expectile)' if m == 'CatBoost' else m
        ax.plot(sub['alpha'], sub['AsymCost_w2_5'] / 1000.0, label=lbl, color=col, marker=mk, linestyle=ls, linewidth=2.0, markersize=6)
    ax.set_xticks(alphas)
    ax.set_xticklabels(alpha_ticks, fontsize=8.8)
    ax.set_xlabel('Biến thể M6 và hệ số phạt alpha (w = 1 + alpha cho e < 0)')
    ax.set_ylabel('AsymCost (w=2.5, nghìn đơn vị)')
    ax.set_title('A. Module M6: Chi phí bất đối xứng AsymCost_w2_5 (All)', pad=8)
    ax.grid(True, linestyle='--', alpha=0.4, color='#94A3B8')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(fontsize=8.1, ncol=2, loc='upper left', frameon=True, facecolor='white')

    # Panel B: M6 Underprediction_pct
    ax = axes[0, 1]
    for m, col, mk, ls in m6_models:
        sub = m6[m6['Model'] == m].sort_values('alpha')
        lbl = f'{m} (Expectile)' if m == 'CatBoost' else m
        ax.plot(sub['alpha'], sub['Underprediction_pct'], label=lbl, color=col, marker=mk, linestyle=ls, linewidth=2.0, markersize=6)
    ax.set_xticks(alphas)
    ax.set_xticklabels(alpha_ticks, fontsize=8.8)
    ax.set_xlabel('Biến thể M6 và hệ số phạt alpha')
    ax.set_ylabel('Underprediction_pct (%) - Tỷ lệ e < 0')
    ax.set_title('B. Module M6: Tỷ lệ dự báo thiếu Underprediction_pct (All)', pad=8)
    ax.grid(True, linestyle='--', alpha=0.4, color='#94A3B8')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(fontsize=8.1, ncol=2, loc='lower left', frameon=True, facecolor='white')

    # Panel C: M7 vs B0 MPIW_hours (All)
    ax = axes[1, 0]
    x = np.arange(len(MODEL_ORDER))
    w = 0.36
    b0_mpiw = [b0.loc[m, 'MPIW_hours'] for m in MODEL_ORDER]
    m7_mpiw = [m7.loc[m, 'MPIW_hours'] for m in MODEL_ORDER]
    ax.bar(x - w / 2, b0_mpiw, width=w, label='B0 (Conformal toàn cục)', color='#94A3B8', edgecolor='#1E293B', linewidth=0.7)
    ax.bar(x + w / 2, m7_mpiw, width=w, label='M7_Adaptive (8 cụm cự ly x loại tàu)', color='#0D9488', edgecolor='#1E293B', linewidth=0.7)
    ax.set_ylim(660, 755)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_ORDER, fontsize=9.0, rotation=15)
    ax.set_ylabel('MPIW trung bình 3 fold (giờ)')
    ax.set_title('C. Module M7 vs B0: Độ rộng khoảng dự báo MPIW (All)', pad=8)
    ax.grid(axis='y', linestyle='--', alpha=0.4, color='#94A3B8')
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for i in range(len(MODEL_ORDER)):
        diff = m7_mpiw[i] - b0_mpiw[i]
        ax.text(x[i] + w / 2 + 0.04, m7_mpiw[i] + 2.0, f'{diff:+.1f}h', ha='center', va='bottom', fontsize=7.4, fontweight='bold', color='#0F766E')
    ax.legend(fontsize=8.5, loc='upper right', frameon=True, facecolor='white')

    # Panel D: M7 vs B0 PICP_90_pct (All, LE_168h, GT_168h)
    ax = axes[1, 1]
    b0_p_all = [b0.loc[m, 'PICP_90_pct'] for m in MODEL_ORDER]
    m7_p_all = [m7.loc[m, 'PICP_90_pct'] for m in MODEL_ORDER]
    b0_p_gt = [b0.loc[m, 'GT168_PICP_90_pct'] for m in MODEL_ORDER]
    m7_p_gt = [m7.loc[m, 'GT168_PICP_90_pct'] for m in MODEL_ORDER]
    b0_p_le = [b0.loc[m, 'LE168_PICP_90_pct'] for m in MODEL_ORDER]
    m7_p_le = [m7.loc[m, 'LE168_PICP_90_pct'] for m in MODEL_ORDER]

    ax.axhline(90.0, color='#B91C1C', linestyle=':', linewidth=1.2, label='Mục tiêu danh nghĩa 90%')
    ax.plot(x, b0_p_le, 'o--', color='#2563EB', alpha=0.55, label='B0 - LE_168h')
    ax.plot(x, m7_p_le, 'o-', color='#1D4ED8', linewidth=2.0, label='M7 - LE_168h')
    ax.plot(x, b0_p_all, 's--', color='#64748B', alpha=0.65, label='B0 - All')
    ax.plot(x, m7_p_all, 's-', color='#0F172A', linewidth=2.0, label='M7 - All')
    ax.plot(x, b0_p_gt, '^--', color='#D97706', alpha=0.65, label='B0 - GT_168h')
    ax.plot(x, m7_p_gt, '^-', color='#B45309', linewidth=2.0, label='M7 - GT_168h (+5.0..+7.2 pp)')

    ax.set_ylim(55, 98)
    ax.set_xticks(x)
    ax.set_xticklabels(MODEL_ORDER, fontsize=9.0, rotation=15)
    ax.set_ylabel('Độ phủ khoảng tin cậy PICP_90 (%)')
    ax.set_title('D. Module M7 vs B0: Độ phủ PICP_90 theo 3 Tầng Chân trời', pad=8)
    ax.grid(True, linestyle='--', alpha=0.4, color='#94A3B8')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(fontsize=7.8, ncol=2, loc='center right', bbox_to_anchor=(1.0, 0.45), frameon=True, facecolor='white')

    fig.suptitle(
        'Đánh giá Chỉ số Chuyên biệt cho Module M6 (Asymmetric Loss) và Module M7 (Conformal Prediction)',
        fontsize=13.0, fontweight='bold', y=1.01
    )
    fig.text(
        0.5, 0.968,
        'Nguồn: runner1_master_summary.csv (B0) & runner2_master_summary.csv (M6, M7) | Trung bình không trọng số 3 fold (Q2, Q3, Q4)',
        ha='center', fontsize=8.8, color='#475569'
    )
    fig.tight_layout(rect=[0, 0, 1, 0.955])
    save_fig(fig, 'fig4_m6_m7_specialized_metrics')


if __name__ == '__main__':
    print(f'Output directory: {OUT_DIR}')
    make_fig1_architecture()
    make_fig2_b0_stratified()
    make_fig3_delta_ablation()
    make_fig4_m6_m7_specialized()
    print('\n[DONE] All 4 Engine v2 figures generated successfully (PNG 300 DPI + PDF).')
