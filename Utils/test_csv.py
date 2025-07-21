import pandas as pd
import re


def read_csv_file(file_path):
    return pd.read_csv(file_path)


def test_assert_csv():
    df = read_csv_file("C:/Users/hbilo/Downloads/Sales.csv")

    # Список обов’язкових полів
    required_fields = ["ім'я товару", "код", "ціна", "тип товару", "емейл"]

    # Перевіряємо, чи є пропущені значення у цих стовпцях
    for field in required_fields:
        assert df[field].isnull().sum() == 0, f"Поле '{field}' містить порожні значення"


    for value in df["тип товару"]:
        assert "Товар" in str(value), f"❌ Некоректний 'тип товару': {value}"


    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    for email in df["емейл"]:
        assert re.match(email_pattern, str(email)), f"❌ Некоректний email: {email}"

    print("✅ Усі перевірки пройдено успішно!")
