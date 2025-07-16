from base.base_page import BasePage
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from pages.payment_page import AssertOrderStatus
import time
from locators.FiltersSellerDashboardOrdersPageLocators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random




class OrderFiltersPage(BasePage):

    def filter_by_select_universal(self, select_xpath: str, column_name: str, allowed_values: list[str] = None):
        # === КРОК 1: Знаходимо індекс колонки
        headers = self.driver.find_elements(By.XPATH, "//table/thead/tr/th")
        column_index = None
        for i, header in enumerate(headers, start=1):
            if column_name in header.text:
                column_index = i
                break

        if column_index is None:
            raise Exception(f"❌ Колонка '{column_name}' не знайдена в таблиці")

        print(f"✅ Колонка '{column_name}' знайдена під індексом: {column_index}")

        # === КРОК 2: Збираємо label-елементи з випадайки
        labels = self.driver.find_elements(By.XPATH, select_xpath)
        visible_labels = [l for l in labels if l.is_displayed()]

        if not visible_labels:
            raise Exception("❌ Не знайдено видимих елементів у випадайці")

        if allowed_values:
            visible_labels = [l for l in visible_labels if l.text.strip() in allowed_values]

        if not visible_labels:
            raise Exception("❌ Немає дозволених значень у випадайці")

        # === КРОК 3: Випадково обираємо та клікаємо
        selected_label = random.choice(visible_labels)
        selected_text = selected_label.text.strip()
        selected_label.click()
        print(f"🎯 Обрано значення: {selected_text}")

        # === КРОК 4: Клік по кнопці "Apply Filters" (опціонально)
        try:
            self.driver.find_element(By.CSS_SELECTOR, "button[title='Apply Filters']").click()
        except:
            pass

        time.sleep(2)

        # === КРОК 5: Збираємо значення з колонки
        cells = self.driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{column_index}]")
        if not cells:
            print("⚠️ У таблиці не знайдено жодного рядка після фільтрації")
            return

        errors = []
        for cell in cells:
            text = cell.text.strip()
            if not text:
                print("⚠️ Пропущено порожню комірку")
                continue
            if selected_text not in text:
                errors.append(f"❌ '{text}' не містить '{selected_text}'")

        if errors:
            raise AssertionError("\n".join(errors))

        print(f"✅ Успішно! Усі непорожні значення містять: '{selected_text}'")









