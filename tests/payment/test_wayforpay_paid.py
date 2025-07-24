import time
import pytest
from selenium.webdriver.common.by import By

import base.base_page
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from Utils.json_reader import load_json
from locators.mono_payment_page import MonoPaymentPage



@pytest.mark.regression      # Цей тест входить у групу regression
@pytest.mark.smoke           # І водночас у групу smoke
@pytest.mark.order(2)        # Має виконуватись другим
def test_m_mono_paid(chrome_driver):

    data = load_json("shipping_data_ukraine.json")
    data_wayforpay = load_json("wayforpay_data_monopay.json")


    payment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com")
    payment.open()
    time.sleep(3)
    payment.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART)
    time.sleep(8)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    time.sleep(3)
    payment.fill_shipping_details(data, "UA")


    # вейфорпей не хоче відкриватись з селф пікап

    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    time.sleep(15)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    payment.do_click(PaymentPageLocators.CHECKBOX_WAYFORPAY)
    payment.do_click(PaymentPageLocators.PlaceOrder4)
    time.sleep(10)

    payment.fill_payment("wayforpay",data_wayforpay)

    time.sleep(3)
    payment.do_click(MonoPaymentPage.WAYFORPAY_SUBMIT)
    time.sleep(15)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    time.sleep(3)
    payment.assert_status(AssertOrderStatus.MY_ACCOUNT_ORDER_STATUS, "Wayforpay Paid")
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.assert_status(AssertOrderStatus.SELLER_DASHBOARD_ORDER_STATUS, "Wayforpay Paid")
    time.sleep(7)








