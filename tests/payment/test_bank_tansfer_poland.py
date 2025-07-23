import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from Utils.json_reader import load_json

def test_m_bank_tansfer_poland(driver):
    data = load_json("shipping_data_poland.json")

    payment = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com/en_PL/")
    payment.open()
    time.sleep(1)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_PL)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART_SECOND)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    payment.fill_shipping_details(data, "PL")

    # payment.do_send_keys(ShippingPageLocators.FIRST_NAME, "Petro")
    # payment.do_send_keys(ShippingPageLocators.MIDDLE_NAME, "Kristof")
    # payment.do_send_keys(ShippingPageLocators.LAST_NAME, "Waltz")
    # payment.do_send_keys(ShippingPageLocators.STREET, "polska vul.")
    # payment.do_send_keys(ShippingPageLocators.CITY, "Wroclaw")
    # payment.do_send_keys(ShippingPageLocators.ZIP, "12-457")
    # payment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")

    time.sleep(5)
    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    time.sleep(1)







# def fill_shipping_details(self, first_name, middle_name, last_name, street, city, zip, phone):
#     self.do_send_keys(ShippingPageLocators.FIRST_NAME, first_name)
#     self.do_send_keys(ShippingPageLocators.MIDDLE_NAME, middle_name)
#     self.do_send_keys(ShippingPageLocators.LAST_NAME, last_name)
#     self.do_send_keys(ShippingPageLocators.STREET, street)
#     self.do_send_keys(ShippingPageLocators.CITY, city)
#     self.do_send_keys(ShippingPageLocators.ZIP, zip)
#     self.do_send_keys(ShippingPageLocators.PHONE_NUMBER, phone)



# payment.fill_shipping_details(
#     first_name="Petro",
#     middle_name="Kristof",
#     last_name="Waltz",
#     street="polska vul.",
#     city="Wroclaw",
#     zip="12-457",
#     phone="0931122111"
# )


#можна завантажити з JSON це, оскільки це хардкод