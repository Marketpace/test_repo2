
from pages.payment_page import AssertOrderStatus
import time
from locators.filter_locators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random
from selenium.webdriver.common.by import By
from pages.Filter_3_Selects import OrderFiltersPage
from locators.seller_dashboard_locators import SellerDashboard


def test_m_filters3_orders(driver):

    filters = OrderFiltersPage(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(3)
    filters.do_click(SellerDashboard.SELLER_DASHBOARD_ORDERS_FILTER_BUTTON)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.status)
    time.sleep(5)


    filters.filter_by_select_universal(
        "//li[contains(@class, 'admin__action-multiselect-menu-inner-item')]//label[@class='admin__action-multiselect-label']",
        "Status",
        allowed_values=["Canceled", "Complete", "Mono Pay Paid"])
    time.sleep(3)


    time.sleep(15)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Approval_Status)
    time.sleep(3)
    filters.filter_by_select_universal(
        "//li[contains(@class, 'admin__action-multiselect-menu-inner-item')]//label[@class='admin__action-multiselect-label']",
        "Approval Status",
        allowed_values=["Disapproved", "Approved"])
    time.sleep(3)


    time.sleep(15)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Payment_Method)
    time.sleep(3)
    filters.filter_by_select_universal(
        "//li[contains(@class, 'admin__action-multiselect-menu-inner-item')]//label[@class='admin__action-multiselect-label']",
        "Payment Method",
        allowed_values=["Mono Pay"])
    time.sleep(3)


    time.sleep(15)
    filters.do_click(FiltersSellerDashboardOrdersPageLocators.Customer_Group)
    time.sleep(3)
    filters.filter_by_select_universal(
        "//li[contains(@class, 'admin__action-multiselect-menu-inner-item')]//label[@class='admin__action-multiselect-label']",
        "Customer Group",
        allowed_values=["General"])
    time.sleep(3)




