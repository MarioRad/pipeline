from pypdf import PdfReader
from reportlab.pdfgen import canvas

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def create_pdf(text, output_path):
    c = canvas.Canvas(output_path)
    y = 800

    for line in text.split("\n"):
        c.drawString(50, y, line[:90])
        y -= 15

        if y < 50:
            c.showPage()
            y = 800

    c.save()