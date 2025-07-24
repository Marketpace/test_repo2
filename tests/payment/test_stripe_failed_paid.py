import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from locators.mono_payment_page import MonoPaymentPage
from Utils.json_reader import load_json
from locators.my_account_page_locators import MyAccountPage

def test_m_stripe_failed_paid(chrome_driver):
    data = load_json("shipping_data_poland.json")
    data_stripe = load_json("payment_data_stripe_decline.json")


    payment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com/en_PL/")
    payment.open()
    time.sleep(1)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_PL)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART_SECOND)
    time.sleep(3)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    payment.fill_shipping_details(data, "PL")

    time.sleep(5)
    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    time.sleep(5)
    payment.do_click(PaymentPageLocators.CHECKBOX_STRIPE)
    payment.do_click(PaymentPageLocators.PlaceOrder2)
    time.sleep(50)
    payment.do_click(MonoPaymentPage.STRIPE_CARD)
    payment.fill_payment("stripe",data_stripe)

    payment.do_click(MonoPaymentPage.STRIPE_SUBMIT)
    payment.open_new_tab("https://store-stage2.softserveinc.com/en_PL/")
    time.sleep(5)
    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)

    payment.assert_status(AssertOrderStatus.MY_ACCOUNT_ORDER_STATUS, "Stripe Failed")
    payment.do_click(MyAccountPage.VIEW_ORDER)
    payment.do_click(MyAccountPage.Pay_Order)

    time.sleep(50)
    payment.do_click(MonoPaymentPage.STRIPE_CARD)
    payment.fill_payment("stripe",data_stripe)
    payment.do_click(MonoPaymentPage.STRIPE_SUBMIT)
    time.sleep(5)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    payment.assert_status(AssertOrderStatus.MY_ACCOUNT_ORDER_STATUS, "Stripe Pay Paid")
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.assert_status(AssertOrderStatus.SELLER_DASHBOARD_ORDER_STATUS, "Stripe Pay Paid")
    time.sleep(7)