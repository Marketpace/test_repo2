import pandas as pd
import re

def read_csv_file(path):
    return pd.read_csv(path, encoding="utf-8")

def test_assert_csv():
    df = read_csv_file("C:/Users/hbilo/Downloads/Sales.csv")

    # 🟡 Список колонок, які повинні бути заповнені
    required_fields = ["ім'я товару", "код", "ціна", "тип товару", "емейл"]

    #  Перевіряємо, чи є порожні значення в цих колонках
    for field in required_fields:
        empty = df[field].isnull().sum()
        print(f"🧪 Перевірка колонки: '{field}', порожніх значень: {empty}")
        assert empty == 0, f"❌ У колонці '{field}' знайдено порожні значення!"

    #  Перевірка, що в полі "тип товару" є слово "Товар"
    for value in df["тип товару"]:
        print(f"🔎 Тип товару: {value}")
        assert "Товар" in str(value), f"❌ Невірний тип товару: {value}"

    #  Перевірка формату email
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    for email in df["емейл"]:
        print(f"📧 Email: {email}")
        assert re.match(email_pattern, str(email)), f"❌ Невірний email: {email}"

    #  Перевірка формату ціни (має бути як 1200.00)
    price_pattern = r"^\d+\.\d{1}$"
    for price in df["ціна"]:
        print(f"💰 Ціна: {price}")
        assert re.match(price_pattern, str(price)), f"❌ Невірний формат ціни: {price} (очікується: 1200.00)"

    #  Якщо всі перевірки пройдені
    print("✅ Усі перевірки пройдено успішно!")