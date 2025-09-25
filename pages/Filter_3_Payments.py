import random
from datetime import datetime
from selenium.webdriver.common.by import By
from Loger_Config.Logger_Configuration import logger
from base.base_page import BasePage


class OrderFiltersPage(BasePage):

    def filter_by_calendar_simple(self, calendar_name: str, column_name: str, date_format: str):
        logger.info(
            f"🔍 Початок фільтрації по календарю для колонки '{column_name}'")
        headers = self.driver.find_elements(By.XPATH, "//table/thead/tr/th")
        col = None
        for i, header in enumerate(headers, start=1):
            if column_name in header.text:
                col = i
                break
        if col is None:
            logger.warning(f"⚠️ Колонка '{column_name}' не знайдена")
            return

        # Отримуємо всі дати з цієї колонки
        all_dates = []
        cells = self.driver.find_elements(
            By.XPATH, f"//table/tbody/tr/td[{col}]")
        for cell in cells:
            try:
                date = datetime.strptime(cell.text.strip(), date_format)
                all_dates.append(date)
            except:
                pass

        # Якщо менше 2 дат — просто вибираємо одну і дублікуємо її
        if len(all_dates) == 0:
            logger.warning(f"⚠️ Немає валідних дат у колонці '{column_name}'")
            return
        elif len(all_dates) == 1:
            from_date = to_date = all_dates[0]
            logger.info(f"📅 Є лише одна дата: {from_date.date()}")
        else:
            from_date, to_date = sorted(random.sample(all_dates, 2))
            logger.info(
                f"📅 Вибрано діапазон: {from_date.date()} — {to_date.date()}")

        from_day = from_date.day
        to_day = to_date.day

        # Вибираємо дати в календарі
        for label, day in [("from", from_day), ("to", to_day)]:
            logger.debug(f"🖱 Клік по календарю '{label}', день {day}")
            self.driver.find_element(
                By.NAME, f"{calendar_name}[{label}]").click()
            self.driver.find_element(
                By.XPATH, f"//td[@data-handler='selectDay']/a[text()='{day}']").click()

        # === КРОК 5: Apply Filters

        self.driver.find_element(
            By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]").click()

        print(f"📅 Обрано: {from_date.date()} — {to_date.date()}")
        logger.info(
            f"✅ Фільтрація завершена: {from_date.date()} — {to_date.date()}")
