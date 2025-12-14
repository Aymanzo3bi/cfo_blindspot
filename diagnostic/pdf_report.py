from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_cfo_report(context):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50

    def draw(text):
        nonlocal y
        pdf.drawString(50, y, text)
        y -= 18

    pdf.setFont("Helvetica-Bold", 16)
    draw("CFO Executive Decision Brief")

    y -= 10
    pdf.setFont("Helvetica", 11)
    draw("Confidential – For Executive Review Only")

    y -= 30
    pdf.setFont("Helvetica-Bold", 13)
    draw("Decision Profile")

    pdf.setFont("Helvetica", 11)
    draw(context["profile"]["profile"])
    y -= 10

    pdf.setFont("Helvetica-Bold", 12)
    draw("Private Insight")

    pdf.setFont("Helvetica", 10)
    for line in context["profile"]["private_text"].split(". "):
        draw(line.strip())

    y -= 15
    pdf.setFont("Helvetica-Bold", 12)
    draw("Why This Profile Fits")

    pdf.setFont("Helvetica", 10)
    for line in context["explanation"].split("\n"):
        draw(line)

    y -= 15
    pdf.setFont("Helvetica-Bold", 12)
    draw("Board-Safe Language")

    pdf.setFont("Helvetica", 10)
    for line in context["profile"]["board_safe_text"].split(". "):
        draw(line.strip())

    pdf.showPage()
    pdf.save()

    buffer.seek(0)
    return buffer
