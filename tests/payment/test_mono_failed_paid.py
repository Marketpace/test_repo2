import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from locators.my_account_page_locators import MyAccountPage
from locators.mono_payment_page import MonoPaymentPage




def test_m_mono_failed_paid(driver):

    payment = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
    payment.open()
    time.sleep(3)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
#   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    payment.do_send_keys(ShippingPageLocators.FIRST_NAME, "Петро")
    payment.do_send_keys(ShippingPageLocators.MIDDLE_NAME, "Миколайович")
    payment.do_send_keys(ShippingPageLocators.LAST_NAME, "Шевченко")
    payment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")
    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    payment.do_click(PaymentPageLocators.CheckboxMonopay)
    payment.do_click(PaymentPageLocators.PlaceOrder)

    payment.do_send_keys(MonoPaymentPage.CartN, "4111111111111111", 5)
    payment.do_send_keys(MonoPaymentPage.Date, "1227", 5)
    payment.do_send_keys(MonoPaymentPage.CVV, "789", 5)
    payment.do_click(MonoPaymentPage.Submit)
    payment.do_click(MonoPaymentPage.Cancel)
    payment.do_click(MonoPaymentPage.CONTINUE)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    time.sleep(3)
    payment.assert_status(AssertOrderStatus.MY_ACCOUNT_ORDER_STATUS, "Mono Pay Failed")
    payment.do_click(MyAccountPage.VIEW_ORDER)
    payment.do_click(MyAccountPage.Pay_Order)
    payment.do_send_keys(MonoPaymentPage.CartN, "4111111111111111", 5)
    payment.do_send_keys(MonoPaymentPage.Date, "1227", 5)
    payment.do_send_keys(MonoPaymentPage.CVV, "789", 5)
    payment.do_click(MonoPaymentPage.Submit)
    payment.do_click(MonoPaymentPage.Ok)
    payment.do_click(MonoPaymentPage.CONTINUE)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    payment.assert_status(AssertOrderStatus.MY_ACCOUNT_ORDER_STATUS, "Mono Pay Paid")
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.assert_status(AssertOrderStatus.SELLER_DASHBOARD_ORDER_STATUS, "Mono Pay Paid")
    time.sleep(7)