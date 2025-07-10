import pdfplumber


def test_invoice_fields_filled():
    file_path = "C:/Users/hbilo/Downloads/invoice_preview (2) PyCharm.pdf"
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text()

    print(text)


def test_pdf():
    file = "C:/Users/hbilo/Downloads/invoice_preview (2) PyCharm.pdf"
    pdf = pdfplumber.open(file)
    text = ""
    for qwerty in pdf.pages:
        text += qwerty.extract_text()


    print(text)