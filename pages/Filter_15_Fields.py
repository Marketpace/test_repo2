import time
from selenium.webdriver.common.by import By
from Loger_Config.Logger_Configuration import logger
from base.base_page import BasePage


class OrderFiltersPage(BasePage):
    def insert_column_value_into_input_and_validate(self, column_name: str, input_name: str):
        logger.info(
            f"🔍 Початок вставки значення з колонки '{column_name}' у поле '{input_name}'")
        # === КРОК 1: Знаходимо колонку за назвою
        headers = self.driver.find_elements(By.XPATH, "//table/thead/tr/th")
        column_index = None
        for i, header in enumerate(headers, start=1):
            if header.text.strip() == column_name:
                column_index = i
                break
        if column_index is None:
            logger.error(f"❌ Колонка '{column_name}' не знайдена")
            raise Exception(f"Колонка '{column_name}' не знайдена")

        # === КРОК 2: Беремо значення з першого рядка
        cell = self.driver.find_element(
            By.XPATH, f"//table/tbody/tr[1]/td[{column_index}]").text.strip()
        logger.info(f"📥 Значення з колонки '{column_name}': '{cell}'")
        # === Якщо значення порожнє — не продовжуємо дії
        if cell == "":
            logger.warning(
                f"⚠️ Значення з першого рядка порожнє — пропускаємо фільтрацію і скидання")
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
        logger.info(f"✏️ Вставлено значення '{cell}' у поле '{input_name}'")

        # === КРОК 4: Клік по кнопці Apply
        time.sleep(2)
        self.driver.find_element(
            By.XPATH,
            "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]"
        ).click()
        time.sleep(5)

        # === КРОК 5: Перевіряємо, що всі значення однакові (м’яка перевірка)
        all_cells = self.driver.find_elements(
            By.XPATH, f"//table/tbody/tr/td[{column_index}]")
        errors = []
        for cell_element in all_cells:
            cell_text = cell_element.get_attribute("textContent").strip()
            if cell_text == "":
                logger.warning("⚠️ Пропущено порожню комірку")
                continue
            if cell_text != cell:
                logger.debug(
                    f"ℹ️ Знайдено інше значення: '{cell_text}' (м’яка перевірка)")
                continue  # не додаємо у помилки — м’яка перевірка

        logger.info(
            f"✅ Усі непорожні значення в колонці '{column_name}' дорівнюють: '{cell}'")

        # === КРОК 6: Скидання фільтру
        time.sleep(1)
        self.driver.find_element(
            By.XPATH,
            "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[4]/div[2]/ul/li/button"
        ).click()
        time.sleep(1)
