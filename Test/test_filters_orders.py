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



def test_m_filters_orders(driver):


    filters = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(1)
    filters.do_click(HomePageLocators.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    time.sleep(3)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.status)
    time.sleep(3)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.statusClosed)
    time.sleep(3)

    checkbox_xpaths = [
        "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[2]/div/div[2]/ul/li[2]/div",
        "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[2]/div/div[2]/ul/li[3]/div",
        "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[2]/div/div[2]/ul/li[4]/div",
        "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[2]/div/div[2]/ul/li[5]/div",

    ]

    # Цикл для натискання кожного чекбоксу за XPath
    for xpath in checkbox_xpaths:
        checkbox = driver.find_element(By.XPATH, xpath)
        checkbox.click()
        time.sleep(1)
        filters.do_click(FiltersSellerDashboardOrdersPageLocators.status)
        time.sleep(1)
        filters.do_click(FiltersSellerDashboardOrdersPageLocators.status)
        time.sleep(1)

