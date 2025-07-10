import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertOrderStatus import AssertOrderStatus
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.MyAccountPage import MyAccountPage


def test_m_mono_failed_paid(driver):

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