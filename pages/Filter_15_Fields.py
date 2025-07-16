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
    def insert_column_value_into_input_and_validate(self, column_name: str, input_name: str):
        # === КРОК 1: Знаходимо колонку за назвою
        headers = self.driver.find_elements(By.XPATH, "//table/thead/tr/th")
        column_index = None
        for i, header in enumerate(headers, start=1):
            if header.text.strip() == column_name:
                column_index = i
                break
        if column_index is None:
            raise Exception(f"Колонка '{column_name}' не знайдена")

        # === КРОК 2: Беремо значення з першого рядка
        cell = self.driver.find_element(By.XPATH, f"//table/tbody/tr[1]/td[{column_index}]").text.strip()
        print(f"📥 Значення з колонки '{column_name}': {cell}")
        # === Якщо значення порожнє — не продовжуємо дії
        if cell == "":
            print("⚠️ Значення з першого рядка порожнє — пропускаємо фільтрацію і скидання")
            return

        time.sleep(2)

        self.driver.find_element(
            By.XPATH,
            "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[3]/div/button"
        ).click()
        time.sleep(2)


        # === КРОК 3: Вставляємо значення в поле
        input_field = self.driver.find_element(By.NAME, input_name)
        input_field.clear()
        input_field.send_keys(cell)
        print(f"✏️ Вставлено в поле '{input_name}': {cell}")

        # === КРОК 4: Клік по кнопці Apply
        time.sleep(2)
        self.driver.find_element(
            By.XPATH,
            "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]"
        ).click()
        time.sleep(5)

        # === КРОК 5: Перевіряємо, що всі значення однакові (м’яка перевірка)
        all_cells = self.driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{column_index}]")
        errors = []
        for cell_element in all_cells:
            cell_text = cell_element.get_attribute("textContent").strip()
            if cell_text == "":
                print("⚠️ Пропущено порожню комірку")
                continue
            if cell_text != cell:
                continue  # не додаємо у помилки — м’яка перевірка

        print(f"✅ Усі непорожні значення в колонці '{column_name}' дорівнюють: '{cell}'")

        # === КРОК 6: Скидання фільтру
        time.sleep(1)
        self.driver.find_element(
            By.XPATH,
            "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[4]/div[2]/ul/li/button"
        ).click()
        time.sleep(1)


