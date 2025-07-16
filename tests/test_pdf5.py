import pdfplumber

def test_pdf_contains_required_keywords():
    file_path = "C:/Users/hbilo/Downloads/invoice_preview (2) PyCharm.pdf"  # заміни шлях, якщо потрібно

    expected_keywords = [
        "Фактура №",
        "Оригинал от",
        "Дата на данъчно събитие",
        "Условия за плащане",
        "ДОСТАВЧИК:", "ПОЛУЧАТЕЛ:",
        "# Описание", "Количество",
        "(BGN)", "(BGN)",
        "Даню основа",
        "ДС 2%",
        "Сума за плащане",
        "Условия на плащане:",
        "Банка:",
        "IBAN:",
        "BIC:"
    ]

    with pdfplumber.open(file_path) as pdf:
        text = pdf.pages[0].extract_text()

    for keyword in expected_keywords:
        assert keyword in text, f"❌ Не знайдено: '{keyword}' у PDF"

    print("✅ Всі ключові фрази знайдено у PDF.")

# 🔽 Якщо хочеш просто запустити як скрипт
if __name__ == "__main__":
    test_pdf_contains_required_keywords()