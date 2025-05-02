import pdfplumber


def test_pdf_table_extraction():
    with pdfplumber.open("C:/Users/hbilo/Downloads/invoice_preview (2) PyCharm.pdf") as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            print(table)
            assert table is not None, "❌ Таблиця не знайдена"









