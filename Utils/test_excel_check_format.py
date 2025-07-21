import pandas
import pandas as pd
import re


def read_excel_file(file_path):
    return pd.read_excel(file_path)


def test_assert_excel():
    df = read_excel_file("C:/Users/hbilo/Downloads/Sales2.xlsx")

    #  Колонки, які обов’язково мають бути заповнені
    required_fields = ["Inv", "SUM_USD", "Email", "ИДОперации"]

    #  Перевірка, чи є порожні значення
    for field in required_fields:
        empty_count = df[field].isnull().sum()
        print(f"🧪 Перевірка колонки '{field}': порожніх значень = {empty_count}")
        assert empty_count == 0, f"❌ Поле '{field}' містить порожні значення!"

    #  Перевірка формату email
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    for email in df["Email"]:
        print(f"📧 Перевіряємо email: {email}")
        assert re.match(email_pattern, str(email)), f"❌ Некоректний email: {email}"

    #  Перевірка формату суми — наприклад, 1000.00
    price_pattern = r"^\d+$"
    for price in df["SUM_USD"]:
        print(f"💰 Сума (USD): {price}")
        assert re.match(price_pattern, str(price)), f"❌ Некоректний формат суми: {price} (очікується: 1000.00)"

    print("✅ Усі перевірки Excel пройдено успішно!")












