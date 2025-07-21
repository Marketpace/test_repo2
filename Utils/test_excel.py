import pandas
import pandas as pd
import re


def read_excel_file(file_path):
    return pd.read_excel(file_path)


def test_assert_excel():
    df = read_excel_file("C:/Users/hbilo/Downloads/Sales2.xlsx")

    # Список обов’язкових полів
    required_fields = ["Inv", "SUM_USD", "EMAIL", "ИДОперации"]


    # Перевіряємо, чи є пропущені значення у цих стовпцях
    for field in required_fields:
        assert df[field].isnull().sum() == 0, f"Поле '{field}' містить порожні значення"


    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    for email in df["EMAIL"]:
        assert re.match(email_pattern, str(email)), f"❌ Некоректний email: {email}"

    print("✅ Усі перевірки пройдено успішно!")












