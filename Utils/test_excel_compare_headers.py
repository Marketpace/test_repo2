import pandas as pd
from pathlib import Path




def test_excel_column_headers_match():
    expected_excel = Path("C:/Users/hbilo/Downloads/Sales2.xlsx")
    actual_excel = Path("C:/Users/hbilo/Downloads/Sales 2025-07-21.xlsx")

    # Зчитуємо перший рядок (назви колонок) з Excel
    expected_headers = pd.read_excel(expected_excel, nrows=0).columns.tolist()
    actual_headers = pd.read_excel(actual_excel, nrows=0).columns.tolist()

    print("🧾 Очікувані заголовки:", expected_headers)
    print("📥 Отримані заголовки: ", actual_headers)

    assert expected_headers == actual_headers, "❌ Назви колонок у Excel не збігаються!"
    print("✅ Назви колонок збігаються.")