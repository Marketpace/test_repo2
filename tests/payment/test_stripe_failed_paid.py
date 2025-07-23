import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from locators.my_account_page_locators import MyAccountPage




def test_m_stripe_failed_paid(driver):
    payment = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com/en_PL/")
    payment.open()
    time.sleep(1)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_FORTH)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    payment.do_send_keys(ShippingPageLocators.FIRST_NAME, "Petro")
    payment.do_send_keys(ShippingPageLocators.MIDDLE_NAME, "Kristof")
    payment.do_send_keys(ShippingPageLocators.LAST_NAME, "Waltz")
    payment.do_send_keys(ShippingPageLocators.STREET, "polska vul.")
    payment.do_send_keys(ShippingPageLocators.CITY, "Wroclaw")
    payment.do_send_keys(ShippingPageLocators.ZIP, "12-457")
    payment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")

    time.sleep(5)
    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    time.sleep(1)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    time.sleep(3)
    payment.nova_poshta_shipped()
    payment.do_click(MyAccountPage.Pay_Order)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    payment.nova_poshta_shipped()
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.mono_paid_assert_seller()
    time.sleep(7)