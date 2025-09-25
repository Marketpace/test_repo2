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

    headers = driver.find_elements(By.XPATH, "//table/thead/tr/th")

    # КРОК 1: Знаходимо колонку 'Customer EMAIL'
    for i in range(len(headers)):
        if headers[i].text.strip() == "Customer Email":
            column_index = i + 1
            break
    else:
        raise Exception("Колонка 'Customer EMAIL' не знайдена")

    # КРОК 2: Беремо перший рядок і колонку з потрібним індексом
    cell = driver.find_element(
        By.XPATH, f"//table/tbody/tr[1]/td[{column_index}]").text.strip()
    print("Текст у колонці 'Customer EMAIL':", cell)

    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)

    # 🆕 ВСТАВЛЯЄМО значення в інпут
    input_field = driver.find_element(By.NAME, "customer_email")
    input_field.clear()
    input_field.send_keys(cell)
    print(f"✏️ Вставлено значення у поле 'magerealorder_id': {cell}")
    time.sleep(3)
    driver.find_element(
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]").click()
    time.sleep(5)

    # КРОК 3: Отримати всі комірки в колонці
    all_cells = driver.find_elements(
        By.XPATH, f"//table/tbody/tr/td[{column_index}]")

    # КРОК 4: Перевірити, що всі значення в колонці однакові
    for k in all_cells:
        cell_text = k.text.strip()
        print(cell_text)
        assert cell_text == cell, f"❌ Значення '{cell_text}' не дорівнює '{cell}'"

    print("✅ Усі значення в колонці 'Customer EMAIL' однакові:", cell)

    time.sleep(1)
    driver.find_element(
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[4]/div[2]/ul/li/button").click()
    time.sleep(1)
