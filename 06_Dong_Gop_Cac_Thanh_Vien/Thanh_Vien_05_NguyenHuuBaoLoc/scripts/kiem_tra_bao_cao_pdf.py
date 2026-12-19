"""Kiểm tra bản PDF báo cáo: trang bắt đầu của từng chương, số trang nội dung chính, và các lỗi định dạng còn sót.

Dùng: python kiem_tra_bao_cao_pdf.py <bao_cao.pdf>
Nội dung chính tính từ trang đầu Chương 1 đến trước trang "TÀI LIỆU THAM KHẢO" (hướng dẫn môn học: 30-50 trang).
"""
import re
import sys

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
doc = pymupdf.open(sys.argv[1])
HEAD = re.compile(r"^(CHƯƠNG \d+\.|PHỤ LỤC [A-Z]\.|TÀI LIỆU THAM KHẢO|MỤC LỤC|DANH MỤC|BẢNG PHÂN CÔNG|NHẬN XÉT)")

starts = {}
for i, page in enumerate(doc):
    lines = [l.strip() for l in page.get_text().split("\n") if l.strip()]
    if lines and lines[0].isdigit():  # dòng số trang ở chân trang được trích ra trước
        lines = lines[1:]
    if lines and HEAD.match(lines[0]) and not re.search(r"\.{5,}", " ".join(lines[:3])):
        starts.setdefault(lines[0][:60], i + 1)

print(f"Tổng số trang: {doc.page_count}")
order = sorted(starts.items(), key=lambda x: x[1])
for idx, (k, v) in enumerate(order):
    end = order[idx + 1][1] - 1 if idx + 1 < len(order) else doc.page_count
    print(f"  trang {v:>3}-{end:<3} ({end - v + 1:>3} tr)  {k}")
c1 = next((v for k, v in order if k.startswith("CHƯƠNG 1.")), None)
ref = next((v for k, v in order if k.startswith("TÀI LIỆU")), None)
if c1 and ref:
    n = ref - c1
    print(f"\nNội dung chính (Chương 1 đến hết Chương 7): {n} trang, yêu cầu 30-50 -> {'ĐẠT' if 30 <= n <= 50 else 'CHƯA ĐẠT'}")

checks = [
    ("Gạch ngang dài (en/em dash)", r"[–—]"),
    ("Từ 'ẩn danh' (nhóm đã chốt 'bút danh hóa')", r"ẩn danh"),
    ("Ký hiệu Markdown còn sót (** # $ `)", r"(?<!\w)\*\*\S|^#{1,6} |\$\\|`"),
    ("Chỗ trống chờ bàn giao", r"CHỜ BÀN GIAO"),
]
for name, pat in checks:
    hits = [(i + 1, l.strip()[:100]) for i, p in enumerate(doc) for l in p.get_text().split("\n") if re.search(pat, l)]
    print(f"\n## {name}: {len(hits)}")
    for h in hits[:12]:
        print("   trang", *h)
