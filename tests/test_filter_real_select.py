from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from pages.payment_page import AssertOrderStatus
import time
from locators.filter_locators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random
from locators.seller_dashboard_locators import SellerDashboard

def test_m_filters3_orders(driver):

    filters = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(5)
    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.status)
    time.sleep(5)

    # КРОК 2: Знайти всі label-елементи
    labels = driver.find_elements(By.XPATH,
                                  "//li[contains(@class, 'admin__action-multiselect-menu-inner-item')]//label[@class='admin__action-multiselect-label']")

    print(f"🔎 Знайдено {len(labels)} чекбоксів у фільтрі")

    if len(labels) < 1:
        raise Exception("❌ Не знайдено чекбоксів у фільтрі")

    # КРОК 3: Випадково вибрати один
    visible_labels = [l for l in labels if l.is_displayed()]
    selected_label = random.choice(visible_labels)
    selected_text = selected_label.text.strip()
    selected_label.click()

    print(f"🎯 Обрано чекбокс: {selected_text}")

    time.sleep(2)

    # КРОК 4: Застосувати фільтр (наприклад, кнопка Apply)
    filters.do_click(SellerDashboard.APPLY_FILTERS)
    time.sleep(5)

    # КРОК 5: Зачекати оновлення таблиці

    # КРОК 6: Перевіряємо, що у всіх рядках таблиці є обране значення
    # (колонку можеш підставити вручну або знайти динамічно)
    column_index = 11  # ← змінити на правильну колонку!

    cells = driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{column_index}]")

    if not cells:
        print("⚠️ У таблиці не знайдено жодного рядка після фільтрації")
    else:
        errors = []
        for cell in cells:
            text = cell.text.strip()
            if text == "":
                print("⚠️ Пропущено порожню комірку")
                continue
            if selected_text not in text:
                errors.append(f"❌ '{text}' не містить '{selected_text}'")

        if errors:
            raise AssertionError("\n".join(errors))

        print(f"✅ Успішно! Усі непорожні значення містять: '{selected_text}'")