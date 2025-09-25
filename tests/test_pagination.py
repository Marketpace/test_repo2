import math
from pages.payment_page import PaymentPage
import time
from locators.filter_locators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random
from selenium.webdriver.common.by import By
from pages.Filter_15_Fields import OrderFiltersPage
from selenium.common.exceptions import NoSuchElementException
from locators.seller_dashboard_locators import SellerDashboard


def test_m_pagination(driver):

    pagination = OrderFiltersPage(
        driver, "https://store-stage2.softserveinc.com")
    pagination.open()
    time.sleep(1)
    pagination.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
    time.sleep(5)

    record = driver.find_element(
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[1]/div").text

    total = int(record.split()[0])  # беремо перше слово і переводимо в int
    print("🔢 Кількість записів:", total)

    records_per_page = 100
    butt = driver.find_element(
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[1]/button").click()
    # Очікуємо кнопку з текстом '100' і клікаємо
    time.sleep(1)
    button = driver.find_element(By.XPATH, "//button[contains(text(), '100')]")
    button.click()

    total_pages = math.ceil(total / records_per_page)
    print(f"📊 Всього записів: {total}")
    print(f"📄 Очікувано сторінок: {total_pages}")

    clicked_pages = 1
    time.sleep(3)
    # while true - також можна , поки вірно буде клікати
    while clicked_pages < total_pages:
        try:

            print(f"➡️ Клікаємо сторінку №{clicked_pages + 1}")
            pagination.do_click(SellerDashboard.NEXT_PER_PAGE)

            clicked_pages += 1

        except NoSuchElementException:
            print("🔚 Кінець сторінок")
            break

    # Отримуємо кнопку NEXT напряму
    next_btn = driver.find_element(*SellerDashboard.NEXT_PER_PAGE)

    # Перевіряємо, чи вона неактивна
    if next_btn.get_attribute("disabled"):
        print("🚫 Кнопка 'NEXT' неактивна — далі не клікаємо.")

    forward_pages = clicked_pages

    # 3. Йдемо назад по сторінках
    print("🔄 Починаємо йти в зворотному напрямку...")
    while clicked_pages > 1:
        try:

            print(f"⬅️ Назад на сторінку №{clicked_pages - 1}")
            pagination.do_click(SellerDashboard.PREVIOUS_PER_PAGE)

            clicked_pages -= 1
        except NoSuchElementException:
            print("🔚 Кінець сторінок (Previous)")
            break

    # 4. Підсумок
    print(f"✅ Проклікали {forward_pages} із {total_pages} сторінок")
