import pdfplumber
from pathlib import Path


def test_pdf_contains_required_keywords():
    file_path = Path("C:/Users/hbilo/Desktop/P/pythonProject1/Utils/expected/invoice_bg_sample.pdf")
    keywords_path = Path("C:/Users/hbilo/Desktop/P/pythonProject1/Utils/expected/invoice_bg_keywords.txt")

    expected_keywords = keywords_path.read_text(encoding="utf-8").splitlines()

    print(f"🔢 Загальна кількість ключових слів: {len(expected_keywords)}")

    # Перевірка: чи немає порожніх рядків у списку
    for index in range(len(expected_keywords)):
        keyword = expected_keywords[index]
        if keyword.strip() == "":
            raise AssertionError(f"❌ Порожній ключ у рядку {index + 1} файлу {keywords_path.name}!")

    # Витягуємо текст із PDF
    with pdfplumber.open(file_path) as pdf:
        text = pdf.pages[0].extract_text()

    print("\n🔍 Починаємо перевірку ключових фраз у PDF:")

    # Перевіряємо кожне ключове слово
    for keyword in expected_keywords:
        if keyword in text:
            print(f"✅ Знайдено: '{keyword}'")
        else:
            raise AssertionError(f"❌ Не знайдено: '{keyword}' у PDF!")

    print("\n ✅  Всі ключові фрази знайдено у PDF.")
