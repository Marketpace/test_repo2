import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertOrderStatus import AssertOrderStatus
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.MyAccountPage import MyAccountPage


def test_m_stripe_failed_paid(driver):
    payment = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com/en_PL/")
    payment.open()
    time.sleep(1)

    payment.do_click(HomePageLocators.RecentlyAdded4)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.AddToCart)
    payment.do_click(ProductPageLocators.MiniCart)
    payment.do_click(ProductPageLocators.ProceedToCheckout)

    payment.do_send_keys(ShippingPageLocators.FirstName, "Petro")
    payment.do_send_keys(ShippingPageLocators.MiddleName, "Kristof")
    payment.do_send_keys(ShippingPageLocators.LastName, "Waltz")
    payment.do_send_keys(ShippingPageLocators.Street, "polska vul.")
    payment.do_send_keys(ShippingPageLocators.City, "Wroclaw")
    payment.do_send_keys(ShippingPageLocators.ZIP, "12-457")
    payment.do_send_keys(ShippingPageLocators.PhoneNumber, "0931122111")

    time.sleep(5)
    payment.do_click(ShippingPageLocators.FromtheOffice)
    payment.do_click(ShippingPageLocators.Next)
    payment.do_click(ShippingPageLocators.RecepientDetailsNext)
    time.sleep(1)

    payment.do_click(HomePageLocators.Arrow)
    payment.do_click(HomePageLocators.MyAccount)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    time.sleep(3)
    payment.nova_poshta_shipped()
    payment.do_click(MyAccountPage.Pay_Order)

    payment.do_click(HomePageLocators.Arrow)
    payment.do_click(HomePageLocators.MyAccount)
    payment.do_click(AssertOrderStatus.MY_ORDERS)
    payment.nova_poshta_shipped()
    payment.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    payment.mono_paid_assert_seller()
    time.sleep(7)