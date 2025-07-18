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
from pages.Filter_Functions import OrderFiltersPage


def test_m_filters3_orders(driver):

    filters = OrderFiltersPage(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(5)
    filters.filter_by_calendar("payment_date", "Payment Date")
    time.sleep(1)