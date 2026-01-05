from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os


def generate_txt(text, output_path):
    with open(output_path, "w") as f:
        f.write(text)


def generate_docx(text, output_path):
    doc = Document()
    for line in text.split("\n"):
        doc.add_paragraph(line)
    doc.save(output_path)


def generate_pdf(text, output_path):
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4
    y = height - 40

    for line in text.split("\n"):
        c.drawString(40, y, line)
        y -= 15
        if y < 40:
            c.showPage()
            y = height - 40

    c.save()
