"""Sinh bảng Markdown cho Chương 5 - phần M5 từ CSV Engine v2 của repo nhóm.

Cách dùng:
    python m5_tables.py <thư mục gốc repo -n-DS317-main> <file .md đầu ra>
Nguồn: 05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/00_Baseline/results/
       05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M5_Chon_Loc_Dac_Trung/results/
       DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/09_Modules/M5_Chon_Loc_Dac_Trung/parameters/seed_42/
"""

import glob
import json
import sys
from pathlib import Path

import pandas as pd

MODELS = ['CatBoost', 'LightGBM', 'XGBoost', 'Bi-LSTM', 'PatchTST', 'TFT', 'ST-GNN']
VARIANTS = ['S1_mi16_raw', 'S2_mi12_raw', 'T1_all20_log1p', 'ST1_mi16_log1p', 'ST2_mi12_log1p']
BASE20 = ['longitude', 'latitude', 'sog', 'cog_sin', 'cog_cos', 'heading_sin', 'heading_cos',
          'length', 'width', 'draft', 'cargo', 'Area_Proxy', 'Volume_Proxy', 'status',
          'vessel_type', 'Is_Tanker', 'berth_lon', 'berth_lat', 'Dist_To_Berth_NM', 'imputation_flag']


def f(x, nd=2, sign=False):
    s = f'{x:+.{nd}f}' if sign else f'{x:.{nd}f}'
    return s


def main(root: Path, out: Path) -> None:
    res1 = root / '05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/00_Baseline/results'
    res2 = root / '05_Output_Cac_Notebook/09_Notebook_Tach_Le_Tung_Module/M5_Chon_Loc_Dac_Trung/results'
    meta_dir = root / 'DS317_R11_Nhom03_HoSoNopDoAn/05_Model/Engine_v2_1_3Seeds/09_Modules/M5_Chon_Loc_Dac_Trung/parameters/seed_42'

    b0 = pd.read_csv(res1 / 'baseline_v2_master_summary_3seeds.csv').assign(Variant='B0_all20_raw')
    m5 = pd.concat([pd.read_csv(p) for p in sorted(res2.glob('m5_selection_*_folds.csv'))])
    df = pd.concat([b0, m5], ignore_index=True)
    key = ['Fold', 'Model']
    lines = []

    # Bảng 1: đặc trưng bị loại theo fold
    lines.append('**Bảng 5.M5.1.** Đặc trưng bị loại bởi bước chọn lọc MI ở từng fold '
                 '(đọc từ `feature_cols` trong 105 tệp meta mô hình).\n')
    lines.append('| Biến thể | k | Fold 1 | Fold 2 | Fold 3 |')
    lines.append('|---|:-:|---|---|---|')
    for tag, k in (('s1_mi16', 16), ('s2_mi12', 12)):
        cells = []
        for fold in (1, 2, 3):
            sets = {tuple(json.loads(Path(p).read_text(encoding='utf-8'))['feature_cols'])
                    for p in glob.glob(str(meta_dir / f'm5_selection_{tag}*_fold{fold}_meta.json'))}
            if len(sets) != 1:
                cells.append(f'không đồng nhất ({len(sets)} tập)')
                continue
            kept = set(sets.pop())
            dropped = [c for c in BASE20 if c not in kept]
            cells.append(', '.join(f'`{c}`' for c in dropped))
        lines.append(f'| `{tag.upper()}` | {k} | ' + ' | '.join(cells) + ' |')
    lines.append('')

    # Bảng 2: Delta LE_168h MAE so với B0, kèm số fold cải thiện
    bb = b0.set_index(key)
    lines.append('**Bảng 5.M5.2.** Thay đổi MAE tầng `LE_168h` so với B0 (giờ, trung bình 3 fold; '
                 'số âm là tốt hơn). Trong ngoặc: số fold có MAE giảm / 3.\n')
    lines.append('| Mô hình | B0 (h) | ' + ' | '.join(f'`{v}`' for v in VARIANTS) + ' |')
    lines.append('|---|:-:|' + ':-:|' * len(VARIANTS))
    for m in MODELS:
        row = [m, f(b0[b0.Model == m]['LE168_MAE_hours'].mean())]
        for v in VARIANTS:
            d = m5[(m5.Variant == v) & (m5.Model == m)].set_index(key)['LE168_MAE_hours'] - bb['LE168_MAE_hours']
            d = d.dropna()
            row.append(f'{f(d.mean(), sign=True)} ({int((d < 0).sum())}/3)')
        lines.append('| ' + ' | '.join(row) + ' |')
    lines.append('')

    # Bảng 3: Đánh đổi toàn cục cho GBDT + 2 DL (B0, T1, ST2)
    cols = [('MAE_hours', 'MAE All'), ('RMSE_hours', 'RMSE All'), ('R2', 'R² All'),
            ('MBE_bias_hours', 'MBE All'), ('Underprediction_pct', 'Dự báo sớm %'),
            ('Within_3h_pct', 'Within ±3h %'), ('LE168_MAE_hours', 'MAE ≤168h'),
            ('LE168_MBE_bias_hours', 'MBE ≤168h'), ('GT168_MAE_hours', 'MAE >168h')]
    lines.append('**Bảng 5.M5.3.** Đánh đổi giữa hai tầng khi dùng `log1p` (trung bình 3 fold). '
                 'Đơn vị giờ trừ khi ghi %.\n')
    lines.append('| Mô hình | Biến thể | ' + ' | '.join(c[1] for c in cols) + ' |')
    lines.append('|---|---|' + ':-:|' * len(cols))
    for m in ['CatBoost', 'LightGBM', 'XGBoost', 'ST-GNN', 'TFT']:
        for v in ['B0_all20_raw', 'T1_all20_log1p', 'ST2_mi12_log1p']:
            g = df[(df.Model == m) & (df.Variant == v)]
            vals = [f(g[c].mean(), 3 if c == 'R2' else 2) for c, _ in cols]
            lines.append(f'| {m} | `{v}` | ' + ' | '.join(vals) + ' |')
    lines.append('')

    # Số liệu tóm tắt dùng trong lời văn
    lines.append('<!-- Số liệu trích dẫn trong lời văn (tự sinh) -->')
    for m, v in (('XGBoost', 'T1_all20_log1p'), ('CatBoost', 'ST2_mi12_log1p'), ('LightGBM', 'ST2_mi12_log1p')):
        g = df[(df.Model == m) & (df.Variant == v)]['LE168_MAE_hours'].mean()
        base = b0[b0.Model == m]['LE168_MAE_hours'].mean()
        lines.append(f'<!-- {m} {v}: LE168 MAE {g:.2f}h vs B0 {base:.2f}h, '
                     f'Δ {g - base:+.2f}h ({100 * (g - base) / base:+.1f}%) -->')
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'Đã ghi {out}')


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
