"""
LetraCerta — Conversor .docx -> .pdf
=====================================

Lê docs/LetraCerta_Projeto_Integrador.docx e renderiza um PDF equivalente
em docs/LetraCerta_Projeto_Integrador.pdf, usando a fonte DejaVu (Unicode).

Suporta: cabeçalhos, parágrafos, listas com marcadores, tabelas e quebras.
"""

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph
from fpdf import FPDF

DOCX = "docs/LetraCerta_Projeto_Integrador.docx"
OUT_PDF = "docs/LetraCerta_Projeto_Integrador.pdf"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

doc = Document(DOCX)


class PDF(FPDF):
    def header(self):
        self.set_font("DejaVu", "", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 6, "LetraCerta - Projeto Integrador", align="R")
        self.ln(8)

    def footer(self):
        self.set_y(-12)
        self.set_font("DejaVu", "", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, f"Pagina {self.page_no()}", align="C")


pdf = PDF()
pdf.add_font("DejaVu", "", FONT)
pdf.add_font("DejaVu", "B", FONT_B)
pdf.set_auto_page_break(auto=True, margin=18)
pdf.add_page()

SIZES = {
    "Heading 1": 14,
    "Heading 2": 12,
    "Heading 3": 11,
    "Normal": 10.5,
    "List Bullet": 10.5,
}


def render_text(text, size, bold=False, bullet=False, color=(20, 20, 20)):
    style = "B" if bold else ""
    pdf.set_font("DejaVu", style, size)
    pdf.set_text_color(*color)
    prefix = "  •  " if bullet else ""
    pdf.multi_cell(pdf.w - 20, 5.5, prefix + text)
    pdf.ln(1.5)


def iter_block_items(parent):
    for child in parent.element.body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, parent)
        elif child.tag == qn("w:tbl"):
            yield Table(child, parent)


for block in iter_block_items(doc):
    if isinstance(block, Paragraph):
        style_name = block.style.name
        text = block.text.strip()
        if not text:
            continue
        size = SIZES.get(style_name, 10.5)

        if style_name == "Heading 1":
            render_text(text, size, bold=True, color=(0, 51, 102))
            pdf.ln(1)
        elif style_name in ("Heading 2", "Heading 3"):
            render_text(text, size, bold=True)
        elif style_name == "List Bullet":
            render_text(text, size, bullet=True)
        else:
            render_text(text, size)

    elif isinstance(block, Table):
        pdf.ln(2)
        data = [[c.text.strip() for c in row.cells] for row in block.rows]
        ncols = len(data[0]) if data else 1
        col_w = (pdf.w - 20) / ncols

        pdf.set_font("DejaVu", "B", 9)
        pdf.set_fill_color(0, 51, 102)
        pdf.set_text_color(255, 255, 255)
        for cell in data[0]:
            pdf.cell(col_w, 7, cell, border=1, fill=True, align="C")
        pdf.ln()

        pdf.set_font("DejaVu", "", 9)
        pdf.set_text_color(20, 20, 20)
        for row in data[1:]:
            for cell in row:
                pdf.cell(col_w, 6.5, cell, border=1, align="C")
            pdf.ln()
        pdf.ln(3)

pdf.output(PDF)
print(f"PDF salvo em: {PDF}")
