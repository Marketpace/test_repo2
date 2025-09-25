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
from locators.seller_dashboard_locators import SellerDashboard


def test_m_filters3_orders(driver):

    filters = PaymentPage(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
    time.sleep(5)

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

    if len(before_values) < 2:
        raise Exception("Недостатньо значень у таблиці для вибору діапазону")

    # КРОК 3: Випадковий вибір 2 значень для фільтра
    value_from, value_to = sorted(random.sample(before_values, 2))
    print(f"🎯 Рандомно вибраний діапазон: {value_from} — {value_to}")

    # КРОК 4: Встановлюємо фільтр
    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    time.sleep(10)
    driver.find_element(
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/fieldset[1]/div[1]/div/input").send_keys(str(value_from))

    driver.find_element(
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/fieldset[1]/div[2]/div/input").send_keys(str(value_to))

    time.sleep(5)
    filters.do_click(SellerDashboard.APPLY_FILTERS)

    # КРОК 5: Зчитуємо значення після фільтрації
    filtered_cells = driver.find_elements(
        By.XPATH, f"//table/tbody/tr/td[{col}]")
    filtered_values = []
    for cell in filtered_cells:
        text = cell.text.strip()
        if text.isdigit():
            val = int(text)
            filtered_values.append(val)
            assert value_from <= val <= value_to, f"❌ {val} поза діапазоном!"

    # КРОК 6: Перевірки
    print(f"📊 До фільтрації: {len(before_values)} значень")
    print(f"✅ Після фільтрації: {len(filtered_values)} значень")

    assert len(filtered_values) <= len(
        before_values), "❌ Рядків стало більше, ніж було"
    assert len(filtered_values) > 0, "❌ Фільтр нічого не знайшов"
    for val in filtered_values:
        assert val in before_values, f"❌ Значення {val} не було у вихідному наборі!"

    print(
        f"🎉 Успіх! Усі значення після фільтрації в діапазоні [{value_from}, {value_to}]")
