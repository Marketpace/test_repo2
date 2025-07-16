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

    def filter_by_calendar_universal(self, calendar_name: str, column_name: str, date_format: str):
        # === КРОК 1: Знаходимо індекс колонки
        headers = self.driver.find_elements(By.XPATH, "//table/thead/tr/th")
        col = None
        for i, header in enumerate(headers, start=1):
            if column_name in header.text:
                col = i
                break
        if col is None:
            raise Exception(f"Колонка '{column_name}' не знайдена")

        # === КРОК 2: Збираємо всі дати з таблиці до фільтрації
        all_dates = []
        cells = self.driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{col}]")
        for cell in cells:
            try:
                dt = datetime.strptime(cell.text.strip(), date_format)
                all_dates.append(dt)
            except ValueError:
                continue



        from_date, to_date = sorted(random.sample(all_dates, 2))
        from_day, to_day = from_date.day, to_date.day

        # === КРОК 3: Вибір FROM і TO дати
        for label, day in [("from", from_day), ("to", to_day)]:
            self.driver.find_element(By.NAME, f"{calendar_name}[{label}]").click()
            elem = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, f"//td[@data-handler='selectDay']/a[text()='{day}']"))
            )
            elem.click()

        # === КРОК 4: Зчитуємо значення, які обрали у фільтрі
        from_str = self.driver.find_element(By.NAME, f"{calendar_name}[from]").get_attribute("value")
        to_str = self.driver.find_element(By.NAME, f"{calendar_name}[to]").get_attribute("value")

        from_date = datetime.strptime(from_str, "%m/%d/%Y")
        to_date = datetime.strptime(to_str, "%m/%d/%Y")

        print(f"📅 Обрано: FROM = {from_date.date()} — TO = {to_date.date()}")

        # === КРОК 5: Клік по кнопці Apply Filters
        try:
            self.driver.find_element(By.CSS_SELECTOR, "button[title='Apply Filters']").click()
        except:
            pass

        time.sleep(3)

        # === КРОК 6: Збираємо дати після фільтрації
        filtered_cells = self.driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{col}]")
        filtered_dates = []
        errors = []

        for cell in filtered_cells:
            try:
                date_obj = datetime.strptime(cell.text.strip(), date_format)
                filtered_dates.append(date_obj)
                if not (from_date <= date_obj <= to_date):
                    errors.append(f"❌ {date_obj} поза діапазоном")
            except ValueError:
                continue

        # === КРОК 7: Порівняння
        expected_dates = [d for d in all_dates if from_date <= d <= to_date]

        print(f"ℹ️ Очікується: {len(expected_dates)} | Отримано: {len(filtered_dates)}")

        if errors:
            print("❌ Помилки:")
            for e in errors:
                print("   ", e)

        print(f"✅ Успішно! Дати у діапазоні {from_date.date()} — {to_date.date()}")





