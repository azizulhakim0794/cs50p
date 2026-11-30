# python3 shirtificate.py

from fpdf import FPDF

text = input("Name: ")

class PDF(FPDF):
    def header(self):
       
        # Setting font: helvetica bold 15
        self.set_font("helvetica", style="", size=35)
        # Moving cursor to the right:

        # Printing title:
        self.cell(0, 30, "CS50 Shirtificate", align="C", border=1)
         # Rendering images:
        page_width = self.w
        image_width = 190

        x = (page_width - image_width) / 2
        top_margin = 40

        self.image("./shirtificate.png", x, top_margin, image_width)
        # self.set_font("Arial", size=30)
        # self.set_text_color(255, 255, 255)

        self.cell(0, 100, f"{text} took CS50", align="C")
        self.set_text_color(255, 255, 255)
        # Performing a line break:
        self.ln(20)


# Instantiation of inherited class
pdf = PDF()
pdf.add_page()
pdf.set_font("Times", size=12)
pdf.output("shirtificate.pdf")