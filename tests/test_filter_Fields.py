
from pages.payment_page import AssertOrderStatus
import time
from locators.FiltersSellerDashboardOrdersPageLocators import FiltersSellerDashboardOrdersPageLocators
from locators.home_page_locators import HomePageLocators
import random
from selenium.webdriver.common.by import By
from pages.Filter_15_Fields import OrderFiltersPage




def test_m_filters3_orders(driver):

    filters = OrderFiltersPage(driver, "https://store-stage2.softserveinc.com")
    filters.open()
    time.sleep(1)
    filters.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(3)

    filters.insert_column_value_into_input_and_validate("Increment Id", "magerealorder_id")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Inventory Number", "inventory_numbers")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Sku", "sku")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Products name", "prod_name")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Customer", "customer_name")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Ship-to Name", "shipping_name")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Bill-to Name", "billing_name")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Total Refunded", "total_refunded")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Shipping Information", "shipping_information")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Shipping Address", "shipping_address")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Billing Address", "billing_address")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Number of payments", "payment_number")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Payment Fee(%)", "payment_fee")
    time.sleep(5)
    filters.insert_column_value_into_input_and_validate("Customer Email", "customer_email")
    time.sleep(5)

