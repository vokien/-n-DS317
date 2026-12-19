"""Ghép Báo cáo Đồ án Cuối kỳ 7 chương (TV05-D2-02).

Đọc bản thảo Markdown/DOCX của từng thành viên trực tiếp từ git (nhánh hoặc PR),
chuẩn hóa định dạng theo DS317_Huong_dan_DO_AN_MON_HOC.pdf mục 4.4 và ghi ra DOCX:
  - A4, lề trái 3 cm, phải 2 cm, trên 2 cm, dưới 2 cm; Times New Roman 13; giãn dòng 1.5; căn đều.
  - Đánh số chương/mục theo cấp (1, 1.1, 1.1.1); bảng, hình, công thức đánh số theo chương.
  - Tiêu đề bảng ở trên, tiêu đề hình ở dưới; công thức đánh số ở lề phải.
  - Trích dẫn khóa BibTeX [key] được đổi sang số IEEE theo thứ tự xuất hiện; danh mục tài liệu sinh từ references.bib.
  - Thay dấu – và — bằng dấu - ASCII.

Cách chạy (cần latex2mathml và Microsoft Office có MML2OMML.XSL):
  python ghep_bao_cao.py --repo <DS317_repo> --out <file.docx> [--log <file.md>]
Sau đó chạy cap_nhat_truong_va_xuat_pdf.ps1 để cập nhật mục lục và xuất PDF.
"""
from __future__ import annotations

import argparse
import copy
import io
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from latex2mathml.converter import convert as latex_to_mathml
from lxml import etree

FONT = "Times New Roman"
TEXT_WIDTH_CM = 16.0  # 21 - 3 - 2
MML2OMML = Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL")
TV05 = "06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_05_NguyenHuuBaoLoc"

# ----------------------------------------------------------------------------------------------
# Danh mục nguồn. ref = nhánh/PR chứa bản mới nhất tại thời điểm ghép; "WT" = cây làm việc hiện tại.
# shift: cộng vào cấp tiêu đề Markdown (## -> cấp 2 khi shift = 0).
# ----------------------------------------------------------------------------------------------
TV02 = "06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_02_DoVanLoc"
TV03 = "06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_03_QuachTuanKiet"
TV04 = "06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_04_HuynhChiKien"
TV06 = "06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_06_LeSyLiem"
TV07 = "06_Dong_Gop_Cac_Thanh_Vien/Thanh_Vien_07_TranHongLinh"

CHAPTERS = [
    (1, "Tổng quan", [
        ("md", "origin/feature/dovanloc", f"{TV02}/Chuong_01_Tong_Quan.md", {}),
    ]),
    (2, "Cơ sở lý thuyết và công trình liên quan", [
        ("md", "WT", f"{TV05}/Chuong_02_SOTA_DAMA.md", {}),
    ]),
    (3, "Dữ liệu", [
        ("md", "pr/41", f"{TV03}/Chuong_03_Du_Lieu_Va_Do_Luong_DAMA.md",
         {"drop_headings": [r"^\(DATA ASSETS", r"^LỜI MỞ ĐẦU", r"^KẾT LUẬN CHƯƠNG"]}),
        ("md", "origin/feature/huynhchikien", f"{TV04}/Chuong_03_Phan_Tien_Xu_Ly_Va_EDA.md", {}),
    ]),
    (4, "Phương pháp đề xuất", [
        ("md", "origin/main", f"{TV04}/buoc2_chuong4.md", {}),
        ("todo", "TV06 (TV06-D2-02): bổ sung mô tả chi tiết 7 mô hình (tham số, chiến lược tinh chỉnh), "
                 "độ đo 5 khoảng rời, kịch bản 80/10/10 3 seed, công cụ và môi trường; thay bản "
                 "`Chuong_04_Do_Do_Va_3_Nhom_Thoi_Gian.md` (vẫn dùng 3 nhóm thời gian)."),
    ]),
    (5, "Kết quả thực nghiệm và bàn luận", [
        ("h", 2, "Kết quả tổng hợp theo năm khoảng rời"),
        ("md", "origin/feature/lesyliem", f"{TV06}/time_group_analysis/Phan_Tich_5_Khoang_Roi_Va_M7Plus_3Seeds.md",
         {"base": 3, "drop_headings": [r"^Điểm Nhấn Bàn Giao"]}),
        ("md", "origin/feature/huynhchikien", f"{TV04}/Chuong_05_M1_M2_M4_M8_SHAP.md", {}),
        ("h", 2, "Module M3: kỹ thuật tạo đặc trưng"),
        ("md", "origin/main", f"{TV03}/Chuong_05_Phan_Module_M3_Feature_Engineering.md", {"base": 3}),
        ("h", 2, "Module M5: chọn lọc đặc trưng và biến đổi mục tiêu"),
        ("md", "tv05-moc1", f"{TV05}/Chuong5_Module_M5.md", {"base": 3}),
        ("h", 2, "Module M6: hàm mất mát bất đối xứng"),
        ("docx", "origin/feature/tranhonglinh", f"{TV07}/M6_bao_cao.docx", {"base": 3}),
        ("md", "WT", f"{TV05}/Chuong_05_Phan_Dot24_SOTA_TongHop.md", {}),
        ("h", 2, "Kiểm định thống kê"),
        ("md", "origin/feature/lesyliem", f"{TV06}/statistical_tests/Tong_Hop_Kiem_Dinh_Wilcoxon_Holm_5KhoangRoi_M7Plus.md",
         {"base": 3, "drop_headings": [r"^Số Liệu Bàn Giao"]}),
        ("h", 2, "Phân tích lỗi trên các trường hợp dự báo sai"),
        ("docx", "origin/feature/tranhonglinh", f"{TV07}/Bao_Cao_Phan_Tich_Loi_Case_Study.docx", {"base": 3}),
        ("h", 2, "Quy đổi giá trị nghiệp vụ và đối chiếu ngưỡng chấp nhận"),
        ("todo", "TV06 (TV06-D2-03): mục ROI 5 khoảng rời và bảng đối chiếu ngưỡng chấp nhận 2 tầng; "
                 "chốt số ROI giữa bản PR #28 (Gross 2,689,154.95 USD) và tệp trên main sau PR #40 "
                 "(cấu trúc 4 tầng cũ, Gross 2,053,612 USD)."),
    ]),
    (6, "Ứng dụng và triển khai", [
        ("md", "origin/feature/dovanloc", f"{TV02}/Chuong_06_Ung_Dung_Va_Trien_Khai.md", {}),
    ]),
    (7, "Kết luận và hướng phát triển", [
        ("md", "WT", f"{TV05}/Chuong_07_Ket_Luan_Va_Huong_Phat_Trien.md", {}),
    ]),
]

APPENDICES = [
    ("A", "Hướng dẫn cài đặt và cấu trúc mã nguồn", [
        ("md", "pr/41", f"{TV03}/Phu_Luc_Cai_Dat_Va_Cau_Truc_Ma_Nguon.md", {}),
    ]),
    ("B", "Nhật ký thực nghiệm", [
        ("md", "origin/feature/dovanloc", f"{TV02}/08_QuanLyNhom_BanNhap/Nhat_Ky_Thuc_Nghiem_Tong_Hop.md", {}),
        ("todo", "TV05: bảng đầy đủ Đợt 07-26 (3 fold x 7 mô hình) theo mục 1 của hướng dẫn cập nhật M7+."),
    ]),
    ("C", "Nhật ký thay đổi so với thuyết minh đề tài", [
        ("md", "origin/feature/dovanloc", f"{TV02}/08_QuanLyNhom_BanNhap/Nhat_Ky_Thay_Doi_Va_Doi_Chieu_Lab3.md", {}),
    ]),
    ("D", "Khai báo sử dụng công cụ trí tuệ nhân tạo", [
        ("md", "tv05-moc1", f"{TV05}/Ban_Khai_Bao_Su_Dung_AI.md", {}),
    ]),
]

CONTRIB = ("origin/feature/dovanloc", f"{TV02}/08_QuanLyNhom_BanNhap/Bang_Danh_Gia_Dong_Gop_Cuoi_Ky.md")
BIB = ("WT", f"{TV05}/references.bib")

MEMBERS = [
    ("Võ Đình Kiên", "24520893", "Nhóm trưởng"),
    ("Đỗ Văn Lộc", "24520977", "Thư ký"),
    ("Quách Tuấn Kiệt", "24520911", "Thành viên"),
    ("Huỳnh Chí Kiên", "24520880", "Thành viên"),
    ("Nguyễn Hữu Bảo Lộc", "24520983", "Thành viên"),
    ("Lê Sỹ Liêm", "24520951", "Thành viên"),
    ("Trần Hồng Lĩnh", "24520970", "Thành viên"),
]

ABBREVIATIONS = [
    ("ACI", "Adaptive Conformal Inference - suy diễn phù hợp thích nghi"),
    ("AIS", "Automatic Identification System - hệ thống nhận dạng tự động"),
    ("ATA", "Actual Time of Arrival - thời điểm cập bến thực tế"),
    ("CQR", "Conformalized Quantile Regression - hồi quy phân vị phù hợp"),
    ("DAMA-DMBOK", "Khung tri thức quản lý dữ liệu của tổ chức DAMA International"),
    ("ETA", "Estimated Time of Arrival - thời điểm đến dự kiến"),
    ("GBDT", "Gradient Boosted Decision Trees - cây quyết định tăng cường độ dốc"),
    ("ILWU", "International Longshore and Warehouse Union - nghiệp đoàn công nhân cảng Bờ Tây Hoa Kỳ"),
    ("IMO", "International Maritime Organization - Tổ chức Hàng hải Quốc tế"),
    ("JSD", "Jensen-Shannon Divergence - khoảng cách Jensen-Shannon"),
    ("MAE", "Mean Absolute Error - sai số tuyệt đối trung bình"),
    ("MASE", "Mean Absolute Scaled Error - sai số tuyệt đối chuẩn hóa"),
    ("MILP", "Mixed-Integer Linear Programming - quy hoạch tuyến tính nguyên hỗn hợp"),
    ("MMSI", "Maritime Mobile Service Identity - số nhận dạng tàu"),
    ("MPIW", "Mean Prediction Interval Width - độ rộng trung bình khoảng dự báo"),
    ("NOAA", "National Oceanic and Atmospheric Administration - Cơ quan Khí quyển và Đại dương Hoa Kỳ"),
    ("PICP", "Prediction Interval Coverage Probability - tỉ lệ bao phủ của khoảng dự báo"),
    ("PSI", "Population Stability Index - chỉ số ổn định quần thể"),
    ("RTMA", "Real-Time Mesoscale Analysis - phân tích khí tượng quy mô vừa thời gian thực"),
    ("ROI", "Return on Investment - tỷ suất hoàn vốn"),
    ("SHAP", "SHapley Additive exPlanations - giải thích cộng tính dựa trên giá trị Shapley"),
    ("TOS", "Terminal Operating System - hệ thống quản lý khai thác bến"),
    ("TPE", "Tree-structured Parzen Estimator - bộ ước lượng Parzen dạng cây"),
    ("WAPE", "Weighted Absolute Percentage Error - sai số phần trăm tuyệt đối có trọng số"),
]

# ----------------------------------------------------------------------------------------------
# Tiện ích đọc nguồn
# ----------------------------------------------------------------------------------------------

def read_source(repo: Path, ref: str, path: str) -> bytes:
    if ref == "WT":
        return (repo / path).read_bytes()
    return subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{path}"],
                          check=True, capture_output=True).stdout


def clean_text(s: str) -> str:
    s = s.replace("\r", "")
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
    s = s.replace("\u00a0", " ")
    s = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u26FF\u2700-\u27BF\uFE0F]", "", s)  # biểu tượng cảm xúc
    return s

# ----------------------------------------------------------------------------------------------
# Khối nội dung trung gian
# ----------------------------------------------------------------------------------------------

@dataclass
class Block:
    kind: str                 # heading, para, bullet, number, quote, table, math, code, image, caption, todo
    text: str = ""
    level: int = 0
    rows: list = field(default_factory=list)
    extra: dict = field(default_factory=dict)


CAPTION_RE = re.compile(r"^\**\s*(Bảng|Hình)\s+([A-Z]?[0-9A-Za-z]*(?:[.\-][0-9A-Za-z]+)*)\s*[.:]?\**\s*[:.]?\s*(.*)$")
NUM_PREFIX_RE = re.compile(
    r"^(?:CHƯƠNG\s+\d+\s*[:.\-]?\s*|Chương\s+\d+\s*[:.\-]?\s*|Phụ lục\s+[A-Z]\s*[:.]\s*|"
    r"[A-Z]\.\d+(?:\.\d+)*\.?\s+|\d+(?:\.\d+)*\.?\s+|[A-Z]\.\s+)")


def strip_heading_number(t: str) -> str:
    t = t.strip().strip("*").strip()
    prev = None
    while prev != t:
        prev = t
        t = NUM_PREFIX_RE.sub("", t, count=1).strip()
    t = re.sub(r"\s*\*\([^)]*\)\*\s*$", "", t)  # chú thích nghiêng cuối tiêu đề
    t = t.replace("`", "")
    letters = [c for c in t if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.8:
        words = []
        for w in t.split():
            core = re.sub(r"[^\w]", "", w)
            keep = bool(re.search(r"[\d_]", core)) or core in {
                "DAMA", "DMBOK", "AIS", "NOAA", "RTMA", "ETA", "ATA", "MAE", "PSI", "JSD", "SHAP", "IMO",
                "AccTEMPO", "PREP_27", "RAW_18", "BI", "ML", "DL", "GBDT", "ISO", "UIT", "DS317", "KPDL"}
            words.append(w if keep else w.lower())
        t = " ".join(words)
        t = t[:1].upper() + t[1:]
    return t


def parse_markdown(text: str, opts: dict) -> list[Block]:
    lines = clean_text(text).split("\n")
    blocks: list[Block] = []
    drops = [re.compile(p, re.I) for p in opts.get("drop_headings", [])]
    seen_h2 = False
    dropping = False
    drop_level = 99
    i = 0
    para: list[str] = []
    skipped: list[str] = opts.setdefault("_skipped", [])

    def flush():
        if para:
            blocks.append(Block("para", " ".join(x.strip() for x in para)))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            flush()
            code = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i].rstrip())
                i += 1
            i += 1
            if not dropping:
                blocks.append(Block("code", "\n".join(code)))
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            lvl = len(m.group(1))
            raw = m.group(2).strip()
            if dropping and lvl > drop_level:
                i += 1
                continue
            dropping = False
            if lvl == 1:
                i += 1
                continue
            title = strip_heading_number(raw)
            if any(d.search(title) or d.search(raw) for d in drops):
                dropping, drop_level = True, lvl
                i += 1
                continue
            cm = CAPTION_RE.match(raw.replace("`", ""))
            if cm and cm.group(1) in ("Bảng", "Hình"):
                blocks.append(Block("caption", cm.group(3).strip().strip("*"), extra={"kind": cm.group(1), "old": cm.group(2)}))
            else:
                seen_h2 = True
                blocks.append(Block("heading", title, level=lvl))
            i += 1
            continue
        if dropping:
            i += 1
            continue
        if not seen_h2 and (s.startswith((">", "*(")) or re.match(r"^[-*+]\s+", s)):
            skipped.append(s)  # khối siêu dữ liệu đầu chương (người viết, nguồn, quy chuẩn)
            i += 1
            continue
        if s in ("---", "***", "___") or re.fullmatch(r"-{3,}", s):
            flush(); i += 1; continue
        if not s:
            flush(); i += 1; continue
        if s.startswith("$$"):
            flush()
            buf = s[2:]
            if buf.endswith("$$") and len(buf) >= 2:
                eq = buf[:-2]
            else:
                parts = [buf]
                i += 1
                while i < len(lines) and "$$" not in lines[i]:
                    parts.append(lines[i].strip()); i += 1
                if i < len(lines):
                    parts.append(lines[i].strip().replace("$$", ""))
                eq = " ".join(parts)
            blocks.append(Block("math", eq.strip()))
            i += 1
            continue
        if s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = lines[i].strip()
                r = r.replace("\\|", "\u0001")
                cells = [c.strip().replace("\u0001", "|") for c in r.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            if rows:
                blocks.append(Block("table", rows=rows))
            continue
        im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)", s)
        if im:
            flush()
            blocks.append(Block("image", im.group(1), extra={"src": im.group(2)}))
            i += 1
            continue
        lm = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", ln)
        if lm:
            flush()
            indent = len(lm.group(1).replace("\t", "    ")) // 2
            item = [lm.group(3).strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[i]) \
                    and not lines[i].strip().startswith(("|", "#", "$$", ">", "```")) and lines[i].startswith(" "):
                item.append(lines[i].strip()); i += 1
            kind = "number" if lm.group(2)[0].isdigit() else "bullet"
            blocks.append(Block(kind, " ".join(item), level=min(indent, 2), extra={"marker": lm.group(2)}))
            continue
        if s.startswith(">"):
            flush()
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip().lstrip(">").strip()); i += 1
            blocks.append(Block("quote", " ".join(x for x in q if x)))
            continue
        cm = CAPTION_RE.match(s.replace("`", ""))
        if cm and s.lstrip("*").startswith(("Bảng", "Hình")) and len(s) < 260 and \
                (s.startswith("**") or (i + 2 < len(lines) and (lines[i + 1].strip().startswith("|") or lines[i + 2].strip().startswith("|")))):
            flush()
            blocks.append(Block("caption", cm.group(3).strip().strip("*").strip(), extra={"kind": cm.group(1), "old": cm.group(2)}))
            i += 1
            continue
        para.append(s)
        i += 1
    flush()
    return blocks


def parse_docx(data: bytes, opts: dict) -> list[Block]:
    d = Document(io.BytesIO(data))
    blocks: list[Block] = []
    body = d.element.body
    first = True
    for el in body.iterchildren():
        if el.tag == qn("w:p"):
            from docx.text.paragraph import Paragraph
            p = Paragraph(el, d)
            txt = clean_text(p.text).strip()
            if not txt:
                continue
            st = p.style.name if p.style is not None else ""
            if first and not st.startswith("Heading"):
                first = False
                continue  # dòng tiêu đề tài liệu
            first = False
            hm = re.match(r"Heading (\d)", st)
            cm = CAPTION_RE.match(txt)
            if cm and txt.startswith(("Bảng", "Hình")) and len(txt) < 260:
                blocks.append(Block("caption", cm.group(3).strip(), extra={"kind": cm.group(1), "old": cm.group(2)}))
            elif hm:
                blocks.append(Block("heading", strip_heading_number(txt), level=int(hm.group(1))))
            else:
                parts = []
                for r in p.runs:
                    t = clean_text(r.text)
                    if not t:
                        continue
                    if r.bold and t.strip():
                        parts.append(f"**{t}**")
                    else:
                        parts.append(t)
                md = "".join(parts).replace("****", "")
                kind = "bullet" if (st.startswith("List") or txt[:1] in "•-") else "para"
                if kind == "bullet":
                    md = md.lstrip("•- ").strip()
                blocks.append(Block(kind, md))
        elif el.tag == qn("w:tbl"):
            from docx.table import Table
            t = Table(el, d)
            rows = []
            for r in t.rows:
                cells = []
                prev = None
                for c in r.cells:
                    if prev is not None and c._tc is prev:
                        continue
                    prev = c._tc
                    cells.append(clean_text(c.text).strip().replace("\n", "<br>"))
                rows.append(cells)
            blocks.append(Block("table", rows=rows))
    return blocks

# ----------------------------------------------------------------------------------------------
# Viết DOCX
# ----------------------------------------------------------------------------------------------

class Writer:
    def __init__(self, bib: dict, log: list[str]):
        self.doc = Document()
        self.bib = bib
        self.cite_order: list[str] = []
        self.unknown_cites: set[str] = set()
        self.log = log
        self.chap = "0"
        self.counters = [0, 0, 0, 0]
        self.n_table = self.n_fig = self.n_eq = 0
        self.xslt = etree.XSLT(etree.parse(str(MML2OMML)))
        self.math_fail = 0
        self._setup()

    # --- định dạng chung ---
    def _setup(self):
        sec = self.doc.sections[0]
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.left_margin, sec.right_margin = Cm(3), Cm(2)
        sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)
        st = self.doc.styles
        normal = st["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(13)
        normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        pf = normal.paragraph_format
        pf.line_spacing = 1.5
        pf.space_after = Pt(6)
        pf.space_before = Pt(0)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for lvl, size, bold, italic in [(1, 14, True, False), (2, 13, True, False), (3, 13, True, True), (4, 13, False, True)]:
            h = st[f"Heading {lvl}"]
            h.font.name = FONT
            h.font.size = Pt(size)
            h.font.bold = bold
            h.font.italic = italic
            h.font.color.rgb = RGBColor(0, 0, 0)
            rpr = h.element.get_or_add_rPr()
            rf = rpr.find(qn("w:rFonts"))
            if rf is None:
                rf = OxmlElement("w:rFonts"); rpr.append(rf)
            for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
                rf.set(qn(a), FONT)
            for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
                if rf.get(qn(a)) is not None:
                    del rf.attrib[qn(a)]
            h.paragraph_format.space_before = Pt(12 if lvl > 1 else 0)
            h.paragraph_format.space_after = Pt(6 if lvl > 1 else 18)
            h.paragraph_format.line_spacing = 1.5
            h.paragraph_format.keep_with_next = True
            h.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER if lvl == 1 else WD_ALIGN_PARAGRAPH.LEFT
        for name in ("Chu thich bang", "Chu thich hinh"):
            s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            s.base_style = normal
            s.font.size = Pt(12)
            s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            s.paragraph_format.space_before = Pt(6)
            s.paragraph_format.space_after = Pt(6)
            s.paragraph_format.line_spacing = 1.15
            if name == "Chu thich bang":
                s.paragraph_format.keep_with_next = True
        self._page_number_footer()

    def _page_number_footer(self):
        p = self.doc.sections[0].footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        self._field(p, "PAGE")

    def _field(self, p, code: str, placeholder: str = ""):
        r = p.add_run()
        b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin"); r._r.append(b)
        r2 = p.add_run()
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {code} "; r2._r.append(it)
        r3 = p.add_run()
        s = OxmlElement("w:fldChar"); s.set(qn("w:fldCharType"), "separate"); r3._r.append(s)
        p.add_run(placeholder)
        r4 = p.add_run()
        e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end"); r4._r.append(e)

    def page_break(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # --- nội dung dòng ---
    INLINE = re.compile(
        r"(?P<code>`[^`]+`)|(?P<math>(?<![\\$])\$(?!\$)[^$\n]+?(?<!\\)\$(?!\d))|(?P<bold>\*\*.+?\*\*)|"
        r"(?P<ital>(?<![\w*])\*(?!\s)[^*\n]+?(?<!\s)\*(?![\w*]))|(?P<br><br\s*/?>)|"
        r"(?P<cite>\[[a-z][a-z0-9]*\d{4}[a-z0-9]*\])|(?P<html></?(?:b|i|sup|sub|span|u)[^>]*>)")

    def inline(self, p, text: str, bold=False, italic=False, size=None):
        pos = 0
        for m in self.INLINE.finditer(text):
            if m.start() > pos:
                self._run(p, text[pos:m.start()], bold, italic, size)
            g = m.lastgroup
            v = m.group(0)
            if g == "code":
                self._run(p, v[1:-1], bold, italic, size)
            elif g == "math":
                self._math(p, v[1:-1], size)
            elif g == "bold":
                self.inline(p, v[2:-2], True, italic, size)
            elif g == "ital":
                self.inline(p, v[1:-1], bold, True, size)
            elif g == "br":
                p.add_run().add_break()
            elif g == "cite":
                key = v[1:-1]
                if key in self.bib:
                    if key not in self.cite_order:
                        self.cite_order.append(key)
                    self._run(p, f"[{self.cite_order.index(key) + 1}]", bold, italic, size)
                else:
                    self.unknown_cites.add(key)
                    self._run(p, v, bold, italic, size)
            pos = m.end()
        if pos < len(text):
            self._run(p, text[pos:], bold, italic, size)

    def _run(self, p, t, bold, italic, size):
        t = t.replace("\\_", "_").replace("\\*", "*").replace("\\|", "|").replace("`", "")
        if not t:
            return
        r = p.add_run(t)
        r.bold = bold or None
        r.italic = italic or None
        if size:
            r.font.size = Pt(size)

    def _omml(self, latex: str):
        latex = latex.replace("\\,", " ").replace("\\;", " ").replace("\\!", "")
        mml = latex_to_mathml(latex)
        om = self.xslt(etree.fromstring(mml.encode("utf-8")))
        return om.getroot()

    def _math(self, p, latex: str, size=None):
        try:
            el = self._omml(latex)
            p._p.append(etree.fromstring(etree.tostring(el)))
        except Exception as exc:  # công thức không chuyển được: giữ dạng chữ
            self.math_fail += 1
            self.log.append(f"- Công thức không chuyển được ({exc.__class__.__name__}): `{latex[:80]}`")
            self._run(p, latex, False, True, size)

    # --- khối ---
    def heading(self, text: str, level: int, numbered=True):
        if numbered:
            self.counters[level - 1] += 1
            for k in range(level, 4):
                self.counters[k] = 0
            num = ".".join(str(c) for c in [self.chap] + self.counters[1:level]) if level > 1 else self.chap
            label = f"{num}. {text}"
        else:
            label = text
        p = self.doc.add_paragraph(style=f"Heading {level}")
        self.inline(p, label)
        return p

    def chapter(self, num: str, title: str, appendix=False):
        self.page_break()
        self.chap = num
        self.counters = [0, 0, 0, 0]
        self.n_table = self.n_fig = self.n_eq = 0
        p = self.doc.add_paragraph(style="Heading 1")
        p.add_run(f"PHỤ LỤC {num}. {title.upper()}" if appendix else f"CHƯƠNG {num}. {title.upper()}")

    def para(self, text: str, indent=True, align=None):
        p = self.doc.add_paragraph()
        if indent:
            p.paragraph_format.first_line_indent = Cm(1)
        if align is not None:
            p.alignment = align
        self.inline(p, text)
        return p

    def bullet(self, text: str, level=0, marker=None):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(1 + 0.75 * level)
        pf.first_line_indent = Cm(-0.5)
        sym = marker if marker else ("-" if level == 0 else "+")
        self._run(p, f"{sym} ", False, False, None)
        self.inline(p, text)

    def quote(self, text: str):
        p = self.doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1)
        self.inline(p, text, italic=True)

    def todo(self, text: str):
        p = self.doc.add_paragraph()
        r = p.add_run(f"[CHỜ BÀN GIAO] {text}")
        r.bold = True
        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        self.log.append(f"- Chỗ trống Chương/Phụ lục {self.chap}: {text}")

    def caption(self, kind: str, text: str) -> str:
        if kind == "Bảng":
            self.n_table += 1
            label = f"Bảng {self.chap}.{self.n_table}"
            style = "Chu thich bang"
        else:
            self.n_fig += 1
            label = f"Hình {self.chap}.{self.n_fig}"
            style = "Chu thich hinh"
        p = self.doc.add_paragraph(style=style)
        r = p.add_run(label + ". ")
        r.bold = True
        self.inline(p, text)
        return label

    def math_block(self, latex: str):
        self.n_eq += 1
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.first_line_indent = Cm(0)
        ts = pf.tab_stops
        ts.add_tab_stop(Cm(TEXT_WIDTH_CM / 2), WD_TAB_ALIGNMENT.CENTER)
        ts.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT)
        p.add_run("\t")
        self._math(p, latex)
        p.add_run(f"\t({self.chap}.{self.n_eq})")

    def code(self, text: str):
        for ln in text.split("\n") or [""]:
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.line_spacing = 1.0
            pf.space_after = Pt(0)
            pf.left_indent = Cm(0.5)
            pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(ln if ln else " ")
            r.font.name = "Consolas"
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), "Consolas")
            r.font.size = Pt(10)

    def table(self, rows: list[list[str]]):
        ncol = max(len(r) for r in rows)
        t = self.doc.add_table(rows=len(rows), cols=ncol)
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        size = 11 if ncol <= 4 else (10 if ncol <= 7 else 9)
        for ri, r in enumerate(rows):
            for ci in range(ncol):
                cell = t.cell(ri, ci)
                p = cell.paragraphs[0]
                pf = p.paragraph_format
                pf.line_spacing = 1.0
                pf.space_after = Pt(2)
                pf.first_line_indent = Cm(0)
                pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if ri == 0 else WD_ALIGN_PARAGRAPH.LEFT
                txt = r[ci] if ci < len(r) else ""
                self.inline(p, txt, bold=(ri == 0), size=size)
        tr = t.rows[0]._tr
        trpr = tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trpr.append(th)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(0)

    def image(self, data: bytes | None, caption_text: str):
        if data:
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(io.BytesIO(data), width=Cm(14.5))
        else:
            self.todo(f"thiếu tệp hình cho: {caption_text}")
        self.caption("Hình", caption_text)

    # --- ghép một nguồn ---
    def render(self, blocks: list[Block], fetch_image=None, base: int = 2):
        levels = [b.level for b in blocks if b.kind == "heading"]
        if levels:
            delta = base - min(levels)
            for b in blocks:
                if b.kind == "heading":
                    b.level = max(2, min(b.level + delta, 4))
        # đánh số lại bảng/hình trong nguồn và cập nhật các tham chiếu trong chính nguồn đó
        mapping: dict[tuple[str, str], str] = {}
        nt, nf = self.n_table, self.n_fig
        for b in blocks:
            if b.kind == "caption":
                if b.extra["kind"] == "Bảng":
                    nt += 1; mapping[("Bảng", b.extra["old"])] = f"Bảng {self.chap}.{nt}"
                else:
                    nf += 1; mapping[("Hình", b.extra["old"])] = f"Hình {self.chap}.{nf}"
            elif b.kind == "image":
                nf += 1
                cm = CAPTION_RE.match(b.text)
                if cm and b.text.startswith("Hình"):
                    mapping[("Hình", cm.group(2))] = f"Hình {self.chap}.{nf}"

        def remap(s: str) -> str:
            for (k, old), new in sorted(mapping.items(), key=lambda x: -len(x[0][1])):
                if old:
                    s = re.sub(rf"\b{k}\s+{re.escape(old)}(?![0-9A-Za-z])", new, s)
            return s

        for b in blocks:
            if b.kind == "heading":
                self.heading(b.text, b.level)
            elif b.kind == "para":
                self.para(remap(b.text))
            elif b.kind in ("bullet", "number"):
                self.bullet(remap(b.text), b.level, b.extra.get("marker") if b.kind == "number" else None)
            elif b.kind == "quote":
                self.quote(remap(b.text))
            elif b.kind == "table":
                self.table([[remap(c) for c in r] for r in b.rows])
            elif b.kind == "math":
                self.math_block(b.text)
            elif b.kind == "code":
                self.code(b.text)
            elif b.kind == "caption":
                self.caption(b.extra["kind"], remap(b.text))
            elif b.kind == "image":
                cm = CAPTION_RE.match(b.text)
                cap = cm.group(3) if (cm and b.text.startswith("Hình")) else b.text
                self.image(fetch_image(b.extra["src"]) if fetch_image else None, cap)

# ----------------------------------------------------------------------------------------------
# Tài liệu tham khảo IEEE
# ----------------------------------------------------------------------------------------------

def parse_bib(text: str) -> dict[str, dict]:
    out = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        start = m.end()
        depth, j = 1, start
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        body = text[start:j - 1]
        fields = {"_type": m.group(1).lower()}
        for fm in re.finditer(r"(\w+)\s*=\s*", body):
            k = fm.group(1).lower()
            v_start = fm.end()
            if v_start < len(body) and body[v_start] == "{":
                d, q = 1, v_start + 1
                while q < len(body) and d:
                    d += {"{": 1, "}": -1}.get(body[q], 0)
                    q += 1
                v = body[v_start + 1:q - 1]
            elif v_start < len(body) and body[v_start] == '"':
                q = body.index('"', v_start + 1)
                v = body[v_start + 1:q]
            else:
                v = re.match(r"[^,\n]+", body[v_start:]).group(0)
            fields.setdefault(k, re.sub(r"\s+", " ", v.replace("{", "").replace("}", "")).strip())
        for k, v in fields.items():
            fields[k] = latex_accents(v)
        out[m.group(2)] = fields
    return out


ACCENTS = {"`": "\u0300", "'": "\u0301", "^": "\u0302", "~": "\u0303", '"': "\u0308", "c": "\u0327"}


def latex_accents(v: str) -> str:
    import unicodedata
    v = re.sub(r"\\([`'^~\"c])\s*\{?([A-Za-z])\}?", lambda m: unicodedata.normalize("NFC", m.group(2) + ACCENTS[m.group(1)]), v)
    return v.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")


def ieee_authors(a: str) -> str:
    names = [n.strip() for n in re.split(r"\s+and\s+", a) if n.strip()]
    fmt = []
    for n in names:
        if n.lower() == "others":
            fmt.append("et al."); continue
        if "," in n:
            last, first = [x.strip() for x in n.split(",", 1)]
        else:
            parts = n.split()
            last, first = (parts[-1], " ".join(parts[:-1])) if len(parts) > 1 else (n, "")
        init = " ".join(f"{w[0]}." for w in re.split(r"[\s]+", first) if w and w[0].isalpha())
        init = re.sub(r"(\w)\.-(\w)", r"\1.-\2.", init)
        fmt.append(f"{init} {last}".strip())
    if len(fmt) > 6:
        return f"{fmt[0]} et al."
    if len(fmt) <= 2:
        return " and ".join(fmt)
    return ", ".join(fmt[:-1]) + ", and " + fmt[-1]


def ieee_entry(f: dict) -> str:
    t = f.get("_type")
    au = ieee_authors(f["author"]) if f.get("author") else f.get("organization", f.get("institution", ""))
    title = f.get("title", "")
    year = f.get("year", "")
    parts = []
    if t == "article":
        s = f'{au}, "{title}," *{f.get("journal", "")}*'
        if f.get("volume"): s += f', vol. {f["volume"]}'
        if f.get("number"): s += f', no. {f["number"]}'
        if f.get("pages"): s += f', pp. {f["pages"].replace("--", "-")}'
        s += f", {year}"
        parts.append(s)
    elif t in ("inproceedings", "incollection"):
        s = f'{au}, "{title}," in *{f.get("booktitle", "")}*'
        if f.get("pages"): s += f', pp. {f["pages"].replace("--", "-")}'
        s += f", {year}"
        parts.append(s)
    elif t == "book":
        s = f"{au}, *{title}*"
        if f.get("edition"): s += f', {f["edition"]} ed.'
        pub = ", ".join(x for x in [f.get("address"), f.get("publisher")] if x)
        s += f". {pub}, {year}" if pub else f", {year}"
        parts.append(s)
    elif t in ("techreport", "standard"):
        s = f"{au}, *{title}*"
        if f.get("number"): s += f', {f["number"]}'
        s += f", {year}"
        parts.append(s)
    else:
        s = f"{au}, *{title}*"
        if f.get("howpublished"): s += f', {f["howpublished"]}'
        if year: s += f", {year}"
        parts.append(s)
    s = parts[0] + "."
    if f.get("doi"):
        s += f' doi: {f["doi"]}.'
    elif f.get("url"):
        s += f' [Online]. Available: {f["url"]}'
    return s.replace("--", "-")

# ----------------------------------------------------------------------------------------------
# Phần đầu
# ----------------------------------------------------------------------------------------------

def cover(w: Writer, sub=False):
    d = w.doc
    def c(text, size=13, bold=False, before=0, italic=False):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        r.bold, r.italic = bold, italic
        r.font.size = Pt(size)
        return p
    c("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH", 13, True)
    c("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN", 13, True)
    c("KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN", 13, True)
    c("", before=60)
    c("BÁO CÁO ĐỒ ÁN MÔN HỌC", 18, True, 24)
    c("DS317 - KHAI PHÁ DỮ LIỆU TRONG DOANH NGHIỆP", 14, True, 6)
    c("DỰ BÁO THỜI ĐIỂM CẬP CẢNG CỦA TÀU BIỂN", 16, True, 36)
    c("THAY THẾ ETA TỰ KHAI BÁO", 16, True)
    c("Prediction of Vessel Port Arrival Time Replacing Self-Reported ETA", 13, False, 6, True)
    c("Giảng viên hướng dẫn: ThS. Nguyễn Thị Anh Thư", 13, False, 36)
    c("Nhóm 03 - Lớp DS317.R11", 13, True, 6)
    if sub:
        t = d.add_table(rows=len(MEMBERS) + 1, cols=3)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.style = "Table Grid"
        for ci, h in enumerate(["Họ và tên", "MSSV", "Vai trò"]):
            t.cell(0, ci).paragraphs[0].add_run(h).bold = True
        for ri, (n, ms, role) in enumerate(MEMBERS, 1):
            for ci, v in enumerate([n, ms, role]):
                p = t.cell(ri, ci).paragraphs[0]
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.line_spacing = 1.15
                p.add_run(v)
    c("Thành phố Hồ Chí Minh, tháng 12 năm 2026", 13, False, 48, True)


def front_matter(w: Writer, contrib_blocks: list[Block]):
    cover(w)
    w.page_break(); cover(w, sub=True)
    w.page_break()
    w.heading("NHẬN XÉT CỦA GIẢNG VIÊN", 1, numbered=False)
    for _ in range(18):
        p = w.doc.add_paragraph("." * 120)
        p.paragraph_format.first_line_indent = Cm(0)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for title, code in [("MỤC LỤC", 'TOC \\o "1-3" \\h \\z \\u'),
                        ("DANH MỤC BẢNG", 'TOC \\h \\z \\t "Chu thich bang,1"'),
                        ("DANH MỤC HÌNH", 'TOC \\h \\z \\t "Chu thich hinh,1"')]:
        w.page_break()
        w.heading(title, 1, numbered=False)
        p = w.doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(0)
        w._field(p, code, "Nhấn F9 để cập nhật.")
    w.page_break()
    w.heading("DANH MỤC TỪ VIẾT TẮT", 1, numbered=False)
    w.table([["Từ viết tắt", "Ý nghĩa"]] + [[a, b] for a, b in ABBREVIATIONS])
    w.page_break()
    w.heading("BẢNG PHÂN CÔNG VÀ ĐÁNH GIÁ CÔNG VIỆC NHÓM", 1, numbered=False)
    w.chap = "0"
    if contrib_blocks:
        for b in contrib_blocks:
            if b.kind == "table":
                w.table(b.rows)
            elif b.kind in ("para", "quote"):
                w.para(b.text)
    else:
        w.todo("TV02: bảng phân công và đánh giá đóng góp % (tổng 100%).")

# ----------------------------------------------------------------------------------------------

def build(repo: Path, out: Path, log_path: Path | None):
    log: list[str] = []
    bib = parse_bib(read_source(repo, *BIB).decode("utf-8"))
    w = Writer(bib, log)

    def load(kind, ref, path, opts):
        try:
            data = read_source(repo, ref, path)
        except subprocess.CalledProcessError:
            log.append(f"- KHÔNG ĐỌC ĐƯỢC nguồn `{ref}:{path}`")
            return None, None
        log.append(f"- `{ref}` : `{path}`")
        if kind == "docx":
            return parse_docx(data, opts), None
        base = str(Path(path).parent).replace("\\", "/")

        def fetch(src):
            p = f"{base}/{src}" if not src.startswith(("0", "DS317")) else src
            try:
                return read_source(repo, ref, p)
            except subprocess.CalledProcessError:
                log.append(f"- Thiếu hình `{ref}:{p}`")
                return None
        res = parse_markdown(data.decode("utf-8"), opts)
        if opts.get("_skipped"):
            log.append(f"  - bỏ {len(opts['_skipped'])} dòng siêu dữ liệu đầu tệp, ví dụ: `{opts['_skipped'][0][:90]}`")
            opts["_skipped"] = []
        return res, fetch

    cb = []
    try:
        cb = parse_markdown(read_source(repo, *CONTRIB).decode("utf-8"), {})
        cb = [b for b in cb if b.kind == "table"]
    except subprocess.CalledProcessError:
        pass
    front_matter(w, cb)

    log.append("\n## Nguồn đã ghép\n")
    for num, title, parts in CHAPTERS:
        w.chapter(str(num), title)
        for part in parts:
            if part[0] == "h":
                w.heading(part[2], part[1])
            elif part[0] == "todo":
                w.todo(part[1])
            else:
                blocks, fetch = load(*part)
                if blocks is not None:
                    w.render(blocks, fetch, part[3].get("base", 2))

    # Tài liệu tham khảo
    w.page_break()
    w.heading("TÀI LIỆU THAM KHẢO", 1, numbered=False)
    for i, key in enumerate(w.cite_order, 1):
        p = w.doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(1)
        pf.first_line_indent = Cm(-1)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        w._run(p, f"[{i}]\t", False, False, None)
        w.inline(p, ieee_entry(bib[key]))

    for letter, title, parts in APPENDICES:
        w.chapter(letter, title, appendix=True)
        for part in parts:
            if part[0] == "todo":
                w.todo(part[1])
            else:
                blocks, fetch = load(*part)
                if blocks is not None:
                    w.render(blocks, fetch, part[3].get("base", 2))

    out.parent.mkdir(parents=True, exist_ok=True)
    w.doc.save(out)
    log.insert(0, f"# Nhật ký ghép báo cáo\n\n- Tệp ra: `{out.name}`\n- Số tài liệu được trích dẫn: {len(w.cite_order)}\n"
                  f"- Khóa trích dẫn không có trong references.bib: {sorted(w.unknown_cites) or 'không'}\n"
                  f"- Công thức không chuyển được sang OMML: {w.math_fail}\n")
    text = "\n".join(log)
    if log_path:
        log_path.write_text(text, encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--log", type=Path)
    a = ap.parse_args()
    build(a.repo.resolve(), a.out, a.log)
