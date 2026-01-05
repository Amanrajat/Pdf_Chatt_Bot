import fitz  # PyMuPDF
from docx import Document


def parse_pdf(path):
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def parse_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])
