import time
import pytest
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from bs4 import BeautifulSoup
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By



def test_m_auction_assert_notification(chrome_driver):

    test_driver = chrome_driver

    notification = AssertsAuction(test_driver, "https://store-stage2.softserveinc.com/magento_admin/")
    notification.open()
    time.sleep(3)

    notification.do_click(HomePageLocators.Stores_Admin)
    time.sleep(1)
    notification.do_click(HomePageLocators.Email_Log_Admin)
    time.sleep(5)
    notification.do_click(HomePageLocators.Select)
    time.sleep(1)
    notification.do_click(HomePageLocators.View)
    time.sleep(3)

    time.sleep(2)  # ⏱️ необов’язково, але часто потрібно дати час на появу модалки

    # Знаходимо <iframe> всередині відкритої модалки
    iframe = chrome_driver.find_element(By.XPATH, "//aside[contains(@class, '_show')]//iframe")

    # Отримуємо HTML із srcdoc
    srcdoc_html = iframe.get_attribute("srcdoc")

    # Парсимо HTML і шукаємо продукт
    soup = BeautifulSoup(srcdoc_html, "html.parser")
    product_link = soup.find("a", string=lambda s: s and "Laptop HP ProBook" in s)

    # Виводимо результат
    if product_link:
        print("✅ Знайдено:", product_link.text.strip())
    else:
        print("❌ Продукт не знайдено в модалці")