import pdfplumber

def test_pdf_full_text_match():
    file = "C:/Users/hbilo/Downloads/invoice_preview (2) PyCharm.pdf"

    # Очікуваний текст із PDF
    expected_text = """Фактура №: 1
Оригинал от: 2023-01-17
Дата на данъчно събитие: 2023-01-17
Условия за плащане: 14 дни
ДОСТАВЧИК: ПОЛУЧАТЕЛ:
SoftServe BG Григорій Білоус
Ul. Kwitkowa 67 Ul. -
Sofia 11111 Київ
Bulgaria Bulgaria
ЕИК: UIN567 NIP: 11111
ДДС номер: V456778
Цена Стойност
# Описание Количество
(BGN) (BGN)
Laptop Apple MacBook Pro 16
1 1 9.80 9.80
2019 [66572]
Даню основа лв 9.80
ДС 2% лв 0.20
Сума за плащане лв 10.00
Условия на плащане: Банков трансфер
Банка: Universal bank
IBAN: BG5678999
BIC: SW77777"""

    # Зчитуємо весь PDF як один текстовий блок
    with pdfplumber.open(file) as pdf:
        pdf_text = ""
        for page in pdf.pages:
            pdf_text += page.extract_text()



    # Порівняння тексту як є — без strip
    assert expected_text in pdf_text, "❌ PDF не містить очікуваний точний текст"
    print("✅ PDF містить точний очікуваний текст.")