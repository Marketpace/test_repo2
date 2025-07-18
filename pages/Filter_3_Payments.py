from base.base_page import BasePage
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
from datetime import datetime, timedelta



class OrderFiltersPage(BasePage):


    def filter_by_calendar_simple(self, calendar_name: str, column_name: str, date_format: str):
        headers = self.driver.find_elements(By.XPATH, "//table/thead/tr/th")
        col = None
        for i, header in enumerate(headers, start=1):
            if column_name in header.text:
                col = i
                break
        if col is None:
            print(f"⚠️ Колонка '{column_name}' не знайдена")
            return

        # Отримуємо всі дати з цієї колонки
        all_dates = []
        cells = self.driver.find_elements(By.XPATH, f"//table/tbody/tr/td[{col}]")
        for cell in cells:
            try:
                date = datetime.strptime(cell.text.strip(), date_format)
                all_dates.append(date)
            except:
                pass

        # Якщо менше 2 дат — просто вибираємо одну і дублікуємо її
        if len(all_dates) == 0:
            print(f"⚠️ Немає валідних дат у колонці '{column_name}'")
            return
        elif len(all_dates) == 1:
            from_date = to_date = all_dates[0]
        else:
            from_date, to_date = sorted(random.sample(all_dates, 2))

        from_day = from_date.day
        to_day = to_date.day

        # Вибираємо дати в календарі
        for label, day in [("from", from_day), ("to", to_day)]:
            self.driver.find_element(By.NAME, f"{calendar_name}[{label}]").click()
            self.driver.find_element(By.XPATH, f"//td[@data-handler='selectDay']/a[text()='{day}']").click()

        # === КРОК 5: Apply Filters

        self.driver.find_element(By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]").click()

        print(f"📅 Обрано: {from_date.date()} — {to_date.date()}")