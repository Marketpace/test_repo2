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







@pytest.mark.regression      # Цей тест входить у групу regression
@pytest.mark.smoke           # І водночас у групу smoke
@pytest.mark.order(2)        # Має виконуватись другим
def test_m_mono_paid(chrome_driver):

    data = load_json("shipping_data_ukraine.json")

    payment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com")
    payment.open()
    time.sleep(3)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    time.sleep(3)
    payment.fill_shipping_details(data, "UA")


    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    payment.do_click(PaymentPageLocators.CheckboxMonopay)

#    payment.test_steps_by_payment()
#    payment.do_click(PaymentPageLocators.PlaceOrder)

#    payment.do_send_keys(MonoPaymentPage.CartN, "4111111111111111", 5)
#    payment.do_send_keys(MonoPaymentPage.Date, "1227", 5)
#    payment.do_send_keys(MonoPaymentPage.CVV, "789", 5)
#    payment.do_click(MonoPaymentPage.Submit)
#    payment.do_click(MonoPaymentPage.Ok)
#    payment.do_click(MonoPaymentPage.CONTINUE)

    payment.do_click(HomePageLocators.ARROW)
    payment.do_click(HomePageLocators.MYACCOUNT)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    time.sleep(3)
    payment.mono_paid_assert()
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.mono_paid_assert_seller()
    time.sleep(7)








