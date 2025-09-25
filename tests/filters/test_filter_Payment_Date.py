from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from pages.payment_page import PaymentPage
import time
from locators.filter_locators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random
from pages.Filter_3_Payments import OrderFiltersPage
from locators.seller_dashboard_locators import SellerDashboard


def test_m_filters3_orders(driver):

    filters = OrderFiltersPage(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
    time.sleep(8)
    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    time.sleep(1)

    # filters.filter_by_calendar_universal(driver, "Payment MONO_DATE", "payment_date",)
    filters.filter_by_calendar_simple(
        "created_at", "Purchased On", "%b %d, %Y %I:%M:%S %p")
    time.sleep(8)
    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    filters.filter_by_calendar_simple(
        "payment_date", "Payment MONO_DATE", "%Y-%m-%d %H:%M:%S")
    time.sleep(8)
    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    # треба в місяць зробити Refaund
    filters.filter_by_calendar_simple(
        "refunded_date", "Refunded MONO_DATE", "%Y-%m-%d %H:%M:%S")
    time.sleep(8)
