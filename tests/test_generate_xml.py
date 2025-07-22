import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from locators.magento_admin_locators import MagentoAdmin
from locators.seller_dashboard_locators import SellerDashboard


def test_m_generate_invoice(chrome_driver):
    payment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com/en_RO/")
    payment.open()
    time.sleep(1)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_RO)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART_SECOND)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    payment.do_send_keys(ShippingPageLocators.FIRST_NAME, "Alexandru")
    payment.do_send_keys(ShippingPageLocators.LAST_NAME, "Rome")
    payment.do_send_keys(ShippingPageLocators.CITY, "Bucharest")
    payment.do_send_keys(ShippingPageLocators.STREET, "Avenue 23")
    payment.do_send_keys(ShippingPageLocators.ZIP, "12457")
    payment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")
    time.sleep(5)
    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    payment.do_click(PaymentPageLocators.PlaceOrder)

    time.sleep(3)
    payment.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)
    payment.do_click(SellerDashboard.SWITCH_PANEL)
    payment.do_click(SellerDashboard.SWITCH_PANEL_RO)
    payment.do_click(SellerDashboard.EDIT_ORDER)
    payment.do_click(SellerDashboard.CREATE_XML)


