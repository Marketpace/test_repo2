import pdfplumber



def test_invoice_fields_filled():
    file_path = "C:/Users/hbilo/Downloads/invoice_preview (2) PyCharm.pdf"
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text()

    # 🔹 Розбиваємо вручну
    split_text = text.split("ПОЛУЧАТЕЛ:")
    assert len(split_text) > 1, "❌ Не вдалося знайти блок ПОЛУЧАТЕЛ:"

    supplier_part = split_text[0].split("ДОСТАВЧИК:")[-1]
    receiver_part = split_text[1].split("Фактура")[0]  # або просто беремо до кінця

    # 🔹 Перевірка постачальника
    for line in supplier_part.strip().split("\n"):
        if not line.strip():
            continue
        assert line.strip(), f"❌ Порожнє поле у ДОСТАВЧИК: '{line}'"

    # 🔹 Перевірка отримувача
    for line in receiver_part.strip().split("\n"):
        if not line.strip():
            continue
        assert line.strip(), f"❌ Порожнє поле у ПОЛУЧАТЕЛ: '{line}'"

    # 🔹 Таблиця
    found_table = False
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                found_table = True
                for row in table[1:]:
                    for cell in row:
                        assert cell and cell.strip(), f"❌ Порожня клітинка в таблиці: {row}"

    assert found_table, "❌ Таблицю товарів не знайдено"
    print("✅ Всі дані заповнені коректно.")


test_invoice_fields_filled()