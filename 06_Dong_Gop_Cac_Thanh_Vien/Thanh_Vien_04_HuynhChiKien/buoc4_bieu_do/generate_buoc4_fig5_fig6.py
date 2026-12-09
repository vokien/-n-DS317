"""Generate Hình 5 (Residual Distribution) and Hình 6 (MAE by 3 Horizon Groups)
for B0 + CatBoost from b0_catboost_3folds_preds.parquet (pooled 3 folds).

Outputs saved to:
    06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien/buoc4_bieu_do/
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[2]
PQ_PATH = (
    REPO_ROOT
    / '05_Output_Cac_Notebook'
    / '09_Notebook_Tach_Le_Tung_Module' / '00_Baseline'
    / 'detailed_predictions'
    / 'b0_catboost_3folds_preds.parquet'
)
B0_CSV_PATH = (
    REPO_ROOT
    / '05_Output_Cac_Notebook'
    / '09_Notebook_Tach_Le_Tung_Module' / '00_Baseline'
    / 'results'
    / '00_baseline_b0_folds.csv'
)
OUT_DIR = SCRIPT_DIR

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 10,
    'axes.titlesize': 11.2,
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


def save_fig(fig: plt.Figure, stem: str) -> None:
    png_path = OUT_DIR / f'{stem}.png'
    pdf_path = OUT_DIR / f'{stem}.pdf'
    fig.savefig(png_path, dpi=300, bbox_inches='tight', facecolor='white')
    fig.savefig(pdf_path, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f'[SAVED] {png_path.name} ({png_path.stat().st_size:,} bytes) & {pdf_path.name}')


def main() -> None:
    df = pd.read_parquet(PQ_PATH, columns=['Fold', 'Eval_Q', 'y_true', 'y_pred'])
    b0 = pd.read_csv(B0_CSV_PATH)
    b0_cb = b0[b0['Model'] == 'CatBoost'].set_index('Fold')

    # 1. Verify per-fold counts and MAE against 00_baseline_b0_folds.csv
    print('=== DOI CHIEU 3 FOLD VOI 00_baseline_b0_folds.csv ===')
    for fold in ['Fold_1', 'Fold_2', 'Fold_3']:
        sub = df[df['Fold'] == fold]
        yt = sub['y_true'].to_numpy(dtype=np.float64)
        yp = sub['y_pred'].to_numpy(dtype=np.float64)
        err = yp - yt
        le = yt <= 168.0
        gt = yt > 168.0
        ref = b0_cb.loc[fold]
        assert len(sub) == int(ref.N)
        assert abs(np.mean(np.abs(err)) - ref.MAE_hours) < 1e-6
        assert abs(np.mean(np.abs(err[le])) - ref.LE168_MAE_hours) < 1e-6
        assert abs(np.mean(np.abs(err[gt])) - ref.GT168_MAE_hours) < 1e-6
        print(f'  {fold} ({sub["Eval_Q"].iloc[0]}): N={len(sub):,} | All={np.mean(np.abs(err)):.6f} | LE168={np.mean(np.abs(err[le])):.6f} | GT168={np.mean(np.abs(err[gt])):.6f} [PASS]')

    # 2. Compute pooled 3-group stats
    yt_all = df['y_true'].to_numpy(dtype=np.float64)
    yp_all = df['y_pred'].to_numpy(dtype=np.float64)
    res_all = yp_all - yt_all
    valid = np.isfinite(yt_all) & np.isfinite(yp_all)

    group_specs = [
        (
            'Nhóm 1: 0 < y_true < 24 (Siêu ngắn hạn / Cận cảng)',
            '0 < y_true < 24\n(Siêu ngắn hạn / Cận cảng)',
            (yt_all > 0.0) & (yt_all < 24.0) & valid,
            '#0284C7',
        ),
        (
            'Nhóm 2: 24 <= y_true < 72 (Ngắn hạn / Duyên hải)',
            '24 <= y_true < 72\n(Ngắn hạn / Duyên hải)',
            (yt_all >= 24.0) & (yt_all < 72.0) & valid,
            '#0D9488',
        ),
        (
            'Nhóm 3: 72 <= y_true <= 168 (Trung hạn / Ngoài khơi)',
            '72 <= y_true <= 168\n(Trung hạn / Ngoài khơi)',
            (yt_all >= 72.0) & (yt_all <= 168.0) & valid,
            '#D97706',
        ),
    ]

    XLIM = (-150.0, 150.0)
    BINS = np.linspace(XLIM[0], XLIM[1], 101)  # 3-hour bin width

    stats = []
    total_n = 0
    for title_long, label_short, mask, color in group_specs:
        r = res_all[mask]
        n = int(mask.sum())
        total_n += n
        mae = float(np.mean(np.abs(r)))
        mbe = float(np.mean(r))
        med = float(np.median(r))
        out_pct = float(100.0 * np.mean((r < XLIM[0]) | (r > XLIM[1])))
        in_mask = (r >= XLIM[0]) & (r <= XLIM[1])
        hist_vals, _ = np.histogram(r[in_mask], bins=BINS, density=True)
        stats.append({
            'title_long': title_long,
            'label_short': label_short,
            'color': color,
            'n': n,
            'mae': mae,
            'mbe': mbe,
            'med': med,
            'out_pct': out_pct,
            'hist_vals': hist_vals,
        })

    assert total_n == 8_375_980, f'Expected 8,375,980, got {total_n}'
    le168_mask = (yt_all > 0.0) & (yt_all <= 168.0) & valid
    pooled_le168_mae = float(np.mean(np.abs(res_all[le168_mask])))

    print('\n=== BANG THONG KE 3 NHOM (GOP 3 FOLD, TONG n = 8,375,980) ===')
    for s in stats:
        share = 100.0 * s['n'] / total_n
        print(
            f"  {s['title_long']:52s} | n={s['n']:>9,} ({share:5.2f}%) | "
            f"MAE={s['mae']:6.4f}h | MBE={s['mbe']:+7.4f}h | Med={s['med']:+7.4f}h | out[-150,150]={s['out_pct']:.2f}%"
        )
    print(f'  Pooled LE_168h overall: n={total_n:,} | MAE={pooled_le168_mae:.4f}h')

    # =========================================================================
    # FIGURE 5: RESIDUAL DISTRIBUTION BY 3 HORIZON GROUPS (SHARED X-AXIS)
    # =========================================================================
    fig, axes = plt.subplots(3, 1, figsize=(11.5, 9.6), sharex=True)
    bin_centers = 0.5 * (BINS[:-1] + BINS[1:])
    bin_w = BINS[1] - BINS[0]

    for ax, s in zip(axes, stats):
        ax.bar(
            bin_centers, s['hist_vals'], width=bin_w * 0.96,
            color=s['color'], alpha=0.78, edgecolor='#1E293B', linewidth=0.35
        )
        ax.axvline(0.0, color='#B91C1C', linestyle='--', linewidth=1.6, label='Residual = 0 (không sai số)')
        ax.axvline(s['med'], color='#0F172A', linestyle='-', linewidth=1.4, label=f"Trung vị = {s['med']:+.2f}h")

        ax.set_xlim(XLIM)
        ax.set_ylabel('Mật độ (Density)', fontsize=9.5)
        ax.set_title(s['title_long'], fontsize=10.8, loc='left', pad=6)
        ax.grid(True, linestyle='--', alpha=0.4, color='#94A3B8')
        ax.set_axisbelow(True)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        share = 100.0 * s['n'] / total_n
        info_txt = (
            f"n = {s['n']:,} ({share:.2f}%)\n"
            f"MAE (toàn bộ mẫu) = {s['mae']:.2f} giờ\n"
            f"MBE = {s['mbe']:+.2f} giờ | Trung vị = {s['med']:+.2f} giờ\n"
            f"Ngoài khung [-150, +150]h: {s['out_pct']:.2f}%"
        )
        ax.text(
            0.985, 0.93, info_txt, transform=ax.transAxes,
            ha='right', va='top', fontsize=8.5, linespacing=1.35,
            bbox=dict(boxstyle='round,pad=0.35', fc='#F8FAFC', ec='#CBD5E1', lw=0.9)
        )
        ax.legend(loc='upper left', fontsize=8.3, frameon=True, facecolor='white', edgecolor='#CBD5E1')

    axes[-1].set_xlabel('Residual = y_pred - y_true (giờ; âm: dự báo thiếu / tàu đến muộn hơn dự báo, dương: dự báo dư)', fontsize=9.6)
    fig.suptitle(
        'Phân bố Residual (y_pred - y_true) của B0 + CatBoost theo 3 Nhóm Chân trời trong LE_168h',
        fontsize=12.6, fontweight='bold', y=0.995
    )
    fig.text(
        0.5, 0.962,
        'Nguồn: b0_catboost_3folds_preds.parquet (gộp mẫu từ cả 3 fold Q2, Q3, Q4; tổng n = 8,375,980) | Cùng thang trục [-150, +150] giờ, độ rộng bin = 3 giờ',
        ha='center', fontsize=8.5, color='#475569'
    )
    fig.tight_layout(rect=[0, 0, 1, 0.952])
    save_fig(fig, 'fig5_residual_dist_3groups_b0_catboost')

    # =========================================================================
    # FIGURE 6: POOLED MAE BY 3 HORIZON GROUPS (B0 + CATBOOST)
    # =========================================================================
    fig, ax = plt.subplots(figsize=(9.6, 5.6))
    x = np.arange(len(stats))
    maes = [s['mae'] for s in stats]
    cols = [s['color'] for s in stats]
    labels = [s['label_short'] for s in stats]

    bars = ax.bar(x, maes, width=0.52, color=cols, edgecolor='#1E293B', linewidth=0.9, zorder=3)
    ax.axhline(
        pooled_le168_mae, color='#B91C1C', linestyle='--', linewidth=1.5, zorder=4,
        label=f'MAE gộp toàn tầng LE_168h = {pooled_le168_mae:.2f} giờ (n = {total_n:,})'
    )

    ax.set_ylim(0, 74)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.6, fontweight='bold')
    ax.set_ylabel('MAE gộp 3 fold (giờ)', fontsize=10.2)
    ax.set_title(
        'MAE của B0 + CatBoost theo 3 Nhóm Chân trời Đề xuất trong LE_168h',
        fontsize=12.2, fontweight='bold', pad=22
    )
    ax.text(
        0.5, 1.015,
        'Gộp trực tiếp mẫu từ cả 3 fold (Q2, Q3, Q4; tổng n = 8,375,980) | Nguồn: b0_catboost_3folds_preds.parquet',
        transform=ax.transAxes, ha='center', va='bottom', fontsize=8.6, color='#475569'
    )
    ax.grid(axis='y', linestyle='--', alpha=0.45, color='#94A3B8')
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    for i, s in enumerate(stats):
        share = 100.0 * s['n'] / total_n
        y_off = 4.6 if i == 1 else 1.6
        ax.text(
            i, s['mae'] + y_off,
            f"{s['mae']:.2f} giờ\n(n = {s['n']:,} | {share:.1f}%)",
            ha='center', va='bottom', fontsize=9.2, fontweight='bold', color='#0F172A',
            bbox=dict(boxstyle='round,pad=0.2', fc='white', ec='none', alpha=0.88),
            zorder=5,
        )

    ax.legend(loc='upper left', fontsize=9.0, frameon=True, facecolor='#F8FAFC', edgecolor='#CBD5E1')
    fig.tight_layout()
    save_fig(fig, 'fig6_mae_3groups_b0_catboost')
    print('[DONE] Generated Fig 5 & Fig 6 successfully.')


if __name__ == '__main__':
    main()
