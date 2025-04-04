import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertOrderStatus import AssertOrderStatus
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.ShippingPageLocators import ShippingPageLocators


def test_m_mono_paid(driver):

    payment = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
    payment.open()
    time.sleep(3)

    payment.do_click(HomePageLocators.RecentlyAdded2)
#   payment.payment_name()
    payment.do_click(ProductPageLocators.AddToCart)
    payment.do_click(ProductPageLocators.MiniCart)
    payment.do_click(ProductPageLocators.ProceedToCheckout)

    payment.do_send_keys(ShippingPageLocators.FirstName,"Петро")
    payment.do_send_keys(ShippingPageLocators.MiddleName,"Миколайович")
    payment.do_send_keys(ShippingPageLocators.LastName,"Шевченко")
    payment.do_send_keys(ShippingPageLocators.PhoneNumber, "0931122111")
    payment.do_click(ShippingPageLocators.FromtheOffice)
    payment.do_click(ShippingPageLocators.Next)
    payment.do_click(ShippingPageLocators.RecepientDetailsNext)
    payment.do_click(PaymentPageLocators.CheckboxMonopay)
#    payment.do_click(PaymentPageLocators.PlaceOrder)

    payment.do_send_keys(MonoPaymentPage.CartN, "4111111111111111", 5)
    payment.do_send_keys(MonoPaymentPage.Date, "1227", 5)
    payment.do_send_keys(MonoPaymentPage.CVV, "789", 5)
    payment.do_click(MonoPaymentPage.Submit)
    payment.do_click(MonoPaymentPage.Ok)
    payment.do_click(MonoPaymentPage.Continue)

    payment.do_click(HomePageLocators.Arrow)
    payment.do_click(HomePageLocators.MyAccount)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    payment.mono_paid_assert()
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.mono_paid_assert_seller()
    time.sleep(7)





