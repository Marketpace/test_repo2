import csv
from pathlib import Path





def test_csv_column_headers_match():
    expected_csv = Path("C:/Users/hbilo/Desktop/P/pythonProject1/Utils/expected/sales_invoice_email_ua_sample.csv")
    actual_csv = Path("C:/Users/hbilo/Desktop/P/pythonProject1/Utils/actual/Sales actual.csv")

    # Відкриваємо файл з очікуваними (еталонними) даними у форматі CSV
    with expected_csv.open(encoding="utf-8") as f:
        reader = csv.reader(f)
        expected_headers = next(reader)

    # Відкриваємо файл з фактичними (згенерованими) даними
    with actual_csv.open(encoding="utf-8") as f:
        reader = csv.reader(f)
        actual_headers = next(reader)

    print("Очікувані заголовки:", expected_headers)
    print("Отримані заголовки: ", actual_headers)

    assert expected_headers == actual_headers, "❌ Назви колонок у CSV не збігаються!"
    print("✅ Назви колонок збігаються.")