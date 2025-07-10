from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from Functions.AssertOrderStatus import AssertOrderStatus
import time
from Pages.FiltersSellerDashboardOrdersPageLocators import FiltersSellerDashboardOrdersPageLocators
from Pages.HomePageLocators import HomePageLocators


def test_m_filters3_orders(driver):
    filters = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(1)
    filters.do_click(HomePageLocators.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    time.sleep(3)

    # Сортування для кожної колонки
    for column_index in range(5):  # Перевіряємо перші три колонки
        print(f"\nТестування сортування для колонки {column_index + 1}")

        # Отримуємо значення до сортування
        rows = driver.find_elements(By.XPATH, "//table/tbody/tr")              # це буде список , а не один обьект
        original_values = []                                                   # Створення порожнього списку з ім’ям,  є в путівнику
        for row in rows:
            cell = row.find_elements(By.TAG_NAME, "td")[column_index]
            original_values.append(cell.text)

        print("Значення до сортування:", original_values)

        # Клік на заголовок колонки для сортування
        column_header = driver.find_element(By.XPATH, f"//table/thead/tr/th[{column_index + 1}]")
        print(f"Клікаємо на заголовок колонки {column_index + 1}")
        column_header.click()

        # Чекаємо, поки таблиця оновиться після сортування
        time.sleep(1)

        # Отримуємо значення після сортування
        sorted_values = []
        rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
        for row in rows:
            cell = row.find_elements(By.TAG_NAME, "td")[column_index]
            sorted_values.append(cell.text)

        print("Значення після сортування:", sorted_values)

        # Перевірка, чи значення відсортовані (за зростанням або спаданням)
        if original_values != sorted_values:
            print(f"Таблиця була відсортована по колонці {column_index + 1}.")
        else:
            print(f"Таблиця НЕ була відсортована по колонці {column_index + 1}.")

        # Повторне сортування для перевірки другого напрямку
        print(f"Повторне сортування для перевірки зворотного напрямку по колонці {column_index + 1}")
        column_header.click()
        time.sleep(1)

        reversed_sorted_values = []
        rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
        for row in rows:
            cell = row.find_elements(By.TAG_NAME, "td")[column_index]
            reversed_sorted_values.append(cell.text)

        print("Значення після зворотного сортування:", reversed_sorted_values)

        if sorted_values != reversed_sorted_values:
            print(f"Таблиця була відсортована в зворотному напрямку по колонці {column_index + 1}.")
        else:
            print(f"Таблиця НЕ була відсортована в зворотному напрямку по колонці {column_index + 1}.")

    print("\nТестування завершено.")