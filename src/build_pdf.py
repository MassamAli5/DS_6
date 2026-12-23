"""Turn the two Markdown reports into PDFs.

Run from the project folder:   python src/build_pdf.py
Edit the .md files in reports/, never the PDFs. Then run this again.
Supports the Markdown used here: headings, paragraphs, bullet and numbered
lists, tables, images, **bold**, *italic* and `code`.
"""
import html
import re
from pathlib import Path

import matplotlib
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.fonts import addMapping
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"

# DejaVu ships with matplotlib, so the same font (with the sum sign and subscripts) exists on every computer
FONTS = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
for name, file in {"DV": "DejaVuSans.ttf", "DV-B": "DejaVuSans-Bold.ttf", "DV-I": "DejaVuSans-Oblique.ttf",
                   "DV-BI": "DejaVuSans-BoldOblique.ttf", "DV-M": "DejaVuSansMono.ttf"}.items():
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
for b, i, n in [(0, 0, "DV"), (1, 0, "DV-B"), (0, 1, "DV-I"), (1, 1, "DV-BI")]:
    addMapping("DV", b, i, n)

INK, MUTED, BLUE = colors.HexColor("#191919"), colors.HexColor("#555555"), colors.HexColor("#1d5fae")
BODY = ParagraphStyle("body", fontName="DV", fontSize=10, leading=14.5, textColor=INK, spaceAfter=6, alignment=TA_LEFT)
H1 = ParagraphStyle("h1", parent=BODY, fontName="DV-B", fontSize=16, leading=21, spaceAfter=8)
H2 = ParagraphStyle("h2", parent=BODY, fontName="DV-B", fontSize=12, leading=16, spaceBefore=9, spaceAfter=4, textColor=BLUE)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=8.5, leading=11.5, spaceAfter=0)
HEAD = ParagraphStyle("head", parent=CELL, fontName="DV-B")
CAPTION = ParagraphStyle("caption", parent=BODY, fontSize=8.5, leading=11.5, textColor=MUTED, spaceAfter=9)
ITEM = ParagraphStyle("item", parent=BODY, leftIndent=15, bulletIndent=2, spaceAfter=3)
WIDTH = A4[0] - 4 * cm


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r'<font name="DV-M" size="8.5">\1</font>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)


def make_table(lines):
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in lines]
    rows = [rows[0]] + rows[2:]                                    # drop the |---| line
    # Column widths follow the text length, within limits
    weight = [min(max(max(len(r[k]) for r in rows), 1), 48) ** 0.75 for k in range(len(rows[0]))]
    weight = [w if w < 2 else max(w, 7.5) for w in weight]
    widths = [WIDTH * w / sum(weight) for w in weight]
    data = [[Paragraph(inline(c), HEAD if i == 0 else CELL) for c in r] for i, r in enumerate(rows)]
    table = Table(data, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 1, INK),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, colors.HexColor("#cfcfcf")),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 5)]))
    return table


def make_image(path):
    w, h = ImageReader(str(path)).getSize()
    width = min(WIDTH, 9.2 * cm * w / h)
    return Image(str(path), width=width, height=width * h / w)


def parse(md_path):
    blocks = [b for b in re.split(r"\n\s*\n", md_path.read_text(encoding="utf-8").strip()) if b.strip()]
    story, i = [], 0
    while i < len(blocks):
        block = blocks[i].strip("\n"); lines = block.splitlines()
        if block.startswith("# "):
            story.append(Paragraph(inline(block[2:]), H1))
        elif block.startswith("## "):
            story.append(Paragraph(inline(block[3:]), H2))
        elif block.startswith("|"):
            story += [make_table(lines), Spacer(1, 8)]
        elif block.startswith("!["):
            picture = make_image((md_path.parent / re.search(r"\(([^)]+)\)", block).group(1)).resolve())
            group = [picture]
            if i + 1 < len(blocks) and blocks[i + 1].startswith("*Figure"):
                i += 1
                group.append(Paragraph(inline(blocks[i].strip().strip("*")), CAPTION))
            story.append(KeepTogether(group))
        elif re.match(r"(- |\d+\. )", block):
            for line in lines:
                bullet, text = re.match(r"(- |\d+\. )(.*)", line).groups()
                story.append(Paragraph(inline(text), ITEM, bulletText="•" if bullet == "- " else bullet.strip()))
            story.append(Spacer(1, 4))
        else:
            story.append(Paragraph(inline(" ".join(lines)), BODY))
        i += 1
    # Keep each heading with the block that follows it
    out, k = [], 0
    while k < len(story):
        if isinstance(story[k], Paragraph) and story[k].style is H2 and k + 1 < len(story) and not isinstance(story[k + 1], Table):
            out.append(KeepTogether([story[k], story[k + 1]])); k += 2
        else:
            if isinstance(story[k], Paragraph) and story[k].style is H2:
                story[k].keepWithNext = 1
            out.append(story[k]); k += 1
    return out


def footer(title):
    def draw(canvas, doc):
        canvas.saveState(); canvas.setFont("DV", 8); canvas.setFillColor(MUTED)
        canvas.drawString(2 * cm, 1.15 * cm, title)
        canvas.drawRightString(A4[0] - 2 * cm, 1.15 * cm, f"Page {doc.page}")
        canvas.restoreState()
    return draw


for stem, title in [("DS-A6_report", "DS-A6 | Causal claim and sensitivity analysis"),
                    ("DS-A6_decision_memo", "DS-A6 | Decision memo")]:
    target = REPORTS / f"{stem}.pdf"
    doc = SimpleDocTemplate(str(target), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm,
                            bottomMargin=2 * cm, title=title, author="Massam Ali")
    doc.build(parse(REPORTS / f"{stem}.md"), onFirstPage=footer(title), onLaterPages=footer(title))
    print("Wrote", target.relative_to(ROOT))
