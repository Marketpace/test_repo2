import pdfplumber
from pathlib import Path


def test_pdf_full_text_match():
    file = "C:/Users/hbilo/Downloads/invoice_bg_sample.pdf"

    expected_file = Path("C:/Users/hbilo/Desktop/P/pythonProject1/Utils/expected/invoice_bg_text.txt")

    expected_text = expected_file.read_text(encoding="utf-8")
    # Зчитуємо весь PDF як один текстовий блок
    with pdfplumber.open(file) as pdf:
        pdf_text = ""
        for page in pdf.pages:
            pdf_text += page.extract_text()



    # Порівняння тексту як є — без strip
    assert expected_text in pdf_text, "❌ PDF не містить очікуваний точний текст"
    print("✅ PDF містить точний очікуваний текст.")



