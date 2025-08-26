from fpdf import FPDF
from fpdf import Align


def main():
    name = input("Name: ").strip().title()
    pdf = FPDF()
    pdf.add_page()
    pdf.image("shirtificate.png", x=Align.C, y=40, w=150, h=150)
    pdf.set_font("Helvetica", size=36)
    pdf.set_text_color(r=0, g=0, b=0)
    pdf.cell(txt="CS50 Shirtificate", center=True)
    pdf.set_font("Helvetica", size=18)
    pdf.set_text_color(r=255, g=255, b=255)
    pdf.cell(txt=f"{name} took CS50", center=True, h=160)
    pdf.set_auto_page_break(False)
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()