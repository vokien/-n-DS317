"""Chuyển bản thảo Markdown của thành viên 05 sang .docx (Times New Roman 13, quy cách báo cáo DS317).

Hỗ trợ: tiêu đề #..####, đoạn văn, danh sách -, 1., bảng |...|, trích dẫn >, công thức $$...$$,
hình ![chú thích](đường dẫn), chữ **đậm**, *nghiêng*, `mã`, $toán nội dòng$. Bỏ qua chú thích HTML <!-- -->.
Cách dùng: python md_to_docx.py <file.md> [<file.md> ...]   (ghi .docx cạnh file .md)
"""

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = 'Times New Roman'
INLINE = re.compile(r'(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`|\$[^$]+\$)')


def _set_style_font(style, size, bold=None, italic=None, color=None):
    style.font.name = FONT
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts')
        rpr.append(rf)
    for attr in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        if rf.get(qn(attr)) is not None:
            del rf.attrib[qn(attr)]
    for attr in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rf.set(qn(attr), FONT)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    style.font.color.rgb = color or RGBColor(0, 0, 0)


def new_document() -> Document:
    doc = Document()
    for sec in doc.sections:
        sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)
        sec.left_margin, sec.right_margin = Cm(3), Cm(2)
    normal = doc.styles['Normal']
    _set_style_font(normal, 13)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.3
    for name, size in (('Heading 1', 15), ('Heading 2', 14), ('Heading 3', 13), ('Heading 4', 13)):
        _set_style_font(doc.styles[name], size, bold=True, italic=(name == 'Heading 4'))
        doc.styles[name].paragraph_format.space_before = Pt(12)
        doc.styles[name].paragraph_format.space_after = Pt(6)
    for name in ('List Bullet', 'List Number', 'Table Grid'):
        _set_style_font(doc.styles[name], 13 if name != 'Table Grid' else 11)
    return doc


def add_inline(par, text, size=None, base_bold=False, base_italic=False):
    text = text.replace('\\$', '$')
    for part in INLINE.split(text):
        if not part:
            continue
        bold, italic, mono = base_bold, base_italic, False
        if part.startswith('**') and part.endswith('**'):
            part, bold = part[2:-2].replace('`', ''), True
        elif part.startswith('`') and part.endswith('`'):
            part, mono = part[1:-1], True
        elif part.startswith('$') and part.endswith('$') and len(part) > 2:
            part, italic = latex_to_text(part[1:-1]), True
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            part, italic = part[1:-1], True
        run = par.add_run(part)
        run.bold, run.italic = bold, italic
        run.font.name = 'Consolas' if mono else FONT
        if size:
            run.font.size = Pt(size)
        elif mono:
            run.font.size = Pt(11)


def latex_to_text(s: str) -> str:
    rep = {r'\text{': '', r'\frac{': '(', r'\times': '×', r'\le': '≤', r'\ge': '≥',
           r'\mathbb{E}': 'E', r'\alpha': 'α', r'\tau': 'τ', '}{': ') / (', '_{': '_', '^{': '^'}
    for a, b in rep.items():
        s = s.replace(a, b)
    return s.replace('{', '').replace('}', '').replace('\\', '').strip()


def add_table(doc, rows):
    cells =[[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    cells = [c for c in cells if not all(re.fullmatch(r':?-+:?', x or '-') for x in c)]
    ncol = max(len(c) for c in cells)
    t = doc.add_table(rows=len(cells), cols=ncol)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(cells):
        for j in range(ncol):
            cell = t.cell(i, j)
            cell.paragraphs[0].paragraph_format.space_after = Pt(0)
            add_inline(cell.paragraphs[0], row[j] if j < len(row) else '', size=10.5, base_bold=(i == 0))
            if i == 0:
                shd = OxmlElement('w:shd')
                shd.set(qn('w:val'), 'clear')
                shd.set(qn('w:fill'), 'D9E2F3')
                cell._tc.get_or_add_tcPr().append(shd)
    doc.add_paragraph()


def convert(md_path: Path) -> Path:
    doc = new_document()
    lines = md_path.read_text(encoding='utf-8').splitlines()
    i, in_comment = 0, False
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if in_comment or s.startswith('<!--'):
            in_comment = '-->' not in s
            i += 1
            continue
        if not s or s == '---':
            i += 1
            continue
        if s.startswith('$$'):
            buf = s.strip('$')
            while not s.endswith('$$') or (s == '$$' and not buf):
                i += 1
                s = lines[i].strip()
                buf += ' ' + s.strip('$')
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(latex_to_text(buf))
            r.italic = True
            i += 1
            continue
        m = re.match(r'^(#{1,4})\s+(.*)', s)
        if m:
            level = len(m.group(1))
            h = doc.add_heading(level=level)
            add_inline(h, m.group(2))
            i += 1
            continue
        if s.startswith('|'):
            block = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                block.append(lines[i])
                i += 1
            add_table(doc, block)
            continue
        m = re.match(r'^!\[(.*?)\]\((.*?)\)', s)
        if m:
            img = (md_path.parent / m.group(2)).resolve()
            if img.exists():
                doc.add_picture(str(img), width=Cm(15.5))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(cap, m.group(1), size=11, base_italic=True)
            i += 1
            continue
        if s.startswith('>'):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            add_inline(p, s.lstrip('>').strip(), size=12, base_italic=True)
            i += 1
            continue
        m = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)', line)
        if m:
            numbered = m.group(2)[0].isdigit()
            p = doc.add_paragraph(style='List Number' if numbered else 'List Bullet')
            if len(m.group(1)) >= 2:
                p.paragraph_format.left_indent = Cm(1.6)
            add_inline(p, m.group(3))
            i += 1
            continue
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_inline(p, s)
        i += 1
    out = md_path.with_suffix('.docx')
    doc.save(out)
    return out


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        print(convert(Path(arg)))
