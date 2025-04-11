import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertOrderStatus import AssertOrderStatus
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.ShippingPageLocators import ShippingPageLocators



def test_m_mono_paid(chrome_driver):

    shipment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com")
    shipment.open()
    time.sleep(3)

    shipment.do_click(HomePageLocators.RecentlyAdded4)

    shipment.do_click(ProductPageLocators.AddToCart)
    time.sleep(3)
    shipment.do_click(ProductPageLocators.MiniCart)
    shipment.do_click(ProductPageLocators.ProceedToCheckout)

    shipment.do_send_keys(ShippingPageLocators.FirstName,"Петро")
    shipment.do_send_keys(ShippingPageLocators.MiddleName,"Миколайович")
    shipment.do_send_keys(ShippingPageLocators.LastName,"Шевченко")
    shipment.do_send_keys(ShippingPageLocators.PhoneNumber, "0931122111")

    time.sleep(3)
    chrome_driver.delete_all_cookies()
    time.sleep(3)