from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from pages.payment_page import PaymentPage
import time
from locators.filter_locators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random


def test_m_filters3_orders(driver):

    filters = PaymentPage(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
    time.sleep(5)
    value_from = 4983
    value_to = 5005

    # КРОК 1: Знаходимо індекс колонки 'Order'
    headers = driver.find_elements(By.XPATH, "//table/thead/tr/th")
    for i in range(len(headers)):
        if headers[i].text.strip() == "Order ID":
            col = i + 1
            break
    else:
        raise Exception("Колонка 'Order' не знайдена")

    # КРОК 2: Зчитуємо ВСІ значення до фільтрації
    all_cells = driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{col}]")
    before_values = []
    for cell in all_cells:
        text = cell.text.strip()
        if text.isdigit():
            before_values.append(int(text))

    print(f"📊 Значень до фільтрації: {len(before_values)}")

    # КРОК 3: Застосовуємо фільтр
    time.sleep(25)

    # КРОК 4: Зчитуємо значення після фільтрації
    filtered_cells = driver.find_elements(
        By.XPATH, f"//table/tbody/tr/td[{col}]")
    filtered_values = []
    for cell in filtered_cells:
        text = cell.text.strip()
        if text.isdigit():
            val = int(text)
            filtered_values.append(val)
            assert value_from <= val <= value_to, f"❌ {val} поза діапазоном!"

    # КРОК 5: Перевірка кількості
    print(f"✅ Значень після фільтрації: {len(filtered_values)}")
    assert len(filtered_values) <= len(
        before_values), "❌ Після фільтрації рядків стало більше, ніж було!"
    assert len(filtered_values) > 0, "❌ Фільтр не дав жодного результату!"

    print(
        f"🎉 Успіх! {len(filtered_values)} значень у колонці 'Order' входять у діапазон ")

    # КРОК 6: Перевіряємо, що всі відфільтровані значення дійсно були у списку до фільтрації
    for val in filtered_values:
        assert val in before_values, f"❌ Значення {val} не було у вихідному наборі!"
