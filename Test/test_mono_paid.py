import time
import pytest
from selenium.webdriver.common.by import By

import Base.BasePage
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertOrderStatus import AssertOrderStatus
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.ShippingPageLocators import ShippingPageLocators



@pytest.mark.regression      # Цей тест входить у групу regression
@pytest.mark.smoke           # І водночас у групу smoke
@pytest.mark.order(2)        # Має виконуватись другим
def test_m_mono_paid(chrome_driver):

    payment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com")
    payment.open()
    time.sleep(3)

    payment.test_steps_by_payment()
#    payment.do_click(PaymentPageLocators.PlaceOrder)

#    payment.do_send_keys(MonoPaymentPage.CartN, "4111111111111111", 5)
#    payment.do_send_keys(MonoPaymentPage.Date, "1227", 5)
#    payment.do_send_keys(MonoPaymentPage.CVV, "789", 5)
#    payment.do_click(MonoPaymentPage.Submit)
#    payment.do_click(MonoPaymentPage.Ok)
#    payment.do_click(MonoPaymentPage.Continue)

    payment.do_click(HomePageLocators.Arrow)
    payment.do_click(HomePageLocators.MyAccount)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    time.sleep(3)
    payment.mono_paid_assert()
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.mono_paid_assert_seller()
    time.sleep(7)








