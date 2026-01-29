import pdfplumber

def read_pdf(path):
    print(f"--- Reading {path} ---")
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            print(text)
            print("-" * 20)

read_pdf("Invoice_3_Different_Format.pdf")
read_pdf("Invoice_5_Missing_PO.pdf")
