"""Biểu đồ điểm độ sâu 20 khía cạnh (K1-K20) cho Slide phần 2 và mục 1.4.

Số liệu chép từ sheet "4. Thống kê độ sâu" của TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx.
Chạy: python ve_bieu_do_do_sau.py <thư mục đầu ra>
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

SCORES = [
    ('K1', 'Cập nhật động', 0.667), ('K2', 'Sai số theo khung tầm', 0.500),
    ('K3', 'Phủ khung 24-72 h', 0.200), ('K4', 'Chia theo thời gian', 0.333),
    ('K5', 'Nhãn ATA suy từ AIS', 0.250), ('K6', 'Dữ liệu thực, lọc nhẹ', 0.667),
    ('K7', 'Dữ liệu công khai / NOAA', 0.333), ('K8', 'Thời tiết / ngoại sinh', 0.583),
    ('K9', 'So với ETA khai báo', 0.583), ('K10', 'Baseline ngây thơ / vật lý', 0.333),
    ('K11', 'Loss bất đối xứng', 0.167), ('K12', 'Sai số có dấu (sớm/muộn)', 0.333),
    ('K13', 'Khoảng dự báo + bao phủ', 0.083), ('K14', 'Chi phí tính toán', 0.333),
    ('K15', 'Khả năng giải thích', 0.700), ('K16', 'Kiểm định thống kê', 0.167),
    ('K17', 'Mã nguồn / tái lập', 0.333), ('K18', 'Đa cảng / tổng quát hóa', 0.333),
    ('K19', 'Tích hợp quyết định cầu bến', 0.667), ('K20', 'Drift / chất lượng DL / demo', 0.083),
]
GAP = 0.3
GAP_COLOR = '#257de0'     # slot 1 của bảng màu tham chiếu: khoảng trống
OTHER_COLOR = '#c4c4c4'   # xám trung tính: các khía cạnh còn lại
TEXT, TEXT2, GRID = '#191919', '#666666', '#e6e6e6'


def main(out_dir: Path) -> None:
    plt.rcParams['font.family'] = 'Arial'
    data = sorted(SCORES, key=lambda t: t[2])  # thấp nhất ở trên cùng sau khi đảo trục
    labels = [f'{k}  {name}' for k, name, _ in data]
    vals = [v for _, _, v in data]
    colors = [GAP_COLOR if v < GAP else OTHER_COLOR for v in vals]

    fig, ax = plt.subplots(figsize=(10, 7.2), dpi=300)
    y = range(len(data))
    ax.barh(y, vals, height=0.62, color=colors, edgecolor='white', linewidth=2)
    # trục y đảo bằng set_ylim bên dưới
    ax.set_yticks(list(y), labels, fontsize=10.5, color=TEXT)
    for i, v in enumerate(vals):
        ax.text(v + 0.008, i, f'{v:.2f}', va='center', fontsize=9.5,
                color=TEXT if v < GAP else TEXT2, fontweight='bold' if v < GAP else 'normal')

    ax.axvline(GAP, color=TEXT2, linewidth=1.2, linestyle=(0, (4, 3)))
    ax.text(GAP + 0.006, -0.75, 'Ngưỡng khoảng trống = 0.3', fontsize=9.5,
            color=TEXT2, va='center')
    ax.text(GAP + 0.03, 2.5, 'KHOẢNG TRỐNG: 6 khía cạnh có điểm < 0.3\n'
            '(chưa công trình nào giải quyết sâu)', fontsize=10, color=TEXT,
            fontweight='bold', ha='left', va='center')
    ax.set_ylim(len(data) - 0.5, -1.2)

    ax.set_xlim(0, 0.8)
    ax.set_xlabel('Điểm độ sâu = (số bài giải quyết đầy đủ + 0.5 × số bài giải quyết một phần) / số bài áp dụng', fontsize=10, color=TEXT2)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ('top', 'right', 'left'):
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_color(GRID)
    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', colors=TEXT2, labelsize=9.5)
    ax.set_title('Mức độ 6 công trình SOTA đã giải quyết 20 khía cạnh của bài toán ETA',
                 fontsize=13, color=TEXT, loc='left', pad=12, fontweight='bold')
    fig.text(0.01, 0.01, 'Nguồn: TongQuan_RelatedWork_ETA_6BaiBao_v2.xlsx (6 bài báo 2015-2025, '
             'bằng chứng kèm số trang PDF).', fontsize=8.5, color=TEXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / 'bieu_do_diem_do_sau_20_khia_canh.png'
    fig.savefig(path, dpi=300, facecolor='white')
    print(path)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
