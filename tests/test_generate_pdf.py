import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import AssertOrderStatus
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from locators.magento_admin_locators import MagentoAdmin

def test_m_generate_invoice(chrome_driver):
    payment = AssertOrderStatus(chrome_driver, "https://store-stage2.softserveinc.com/en_BG/")
    payment.open()
    time.sleep(1)

    payment.do_click(HomePageLocators.RECENTLY_ADDED_BG)
    #   payment.payment_name()
    payment.do_click(ProductPageLocators.ADD_TO_CART_SECOND)
    payment.do_click(ProductPageLocators.MINI_CART)
    payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    payment.do_send_keys(ShippingPageLocators.FIRST_NAME, "Зарко")
    payment.do_send_keys(ShippingPageLocators.MIDDLE_NAME, "Благович")
    payment.do_send_keys(ShippingPageLocators.LAST_NAME, "Волдимир")
    payment.do_send_keys(ShippingPageLocators.CITY, "Варга")
    payment.do_send_keys(ShippingPageLocators.ZIP, "12457")
    payment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")
    payment.do_send_keys(ShippingPageLocators.PIN_BG, "7891000000")
    time.sleep(5)
    payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    payment.do_click(ShippingPageLocators.NEXT)
    payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
    payment.do_click(PaymentPageLocators.CHECKBOX_BANK_TRANSER)
    payment.do_click(PaymentPageLocators.PlaceOrder)


    time.sleep(1)
    payment.open_new_tab("https://store-stage2.softserveinc.com/magento_admin/")
    payment.do_click(MagentoAdmin.SALES)
    payment.do_click(MagentoAdmin.ORDERS)
    payment.do_click(MagentoAdmin.VIEW_ORDER)
    payment.do_click(MagentoAdmin.INVOICE_TAB)
    payment.do_send_keys(MagentoAdmin.INVOICE_NUMBER, "1")
    payment.do_click(MagentoAdmin.INVOICE_DATE)
    payment.do_click(MagentoAdmin.GO_TODAY)
    payment.do_click(MagentoAdmin.CLOSE)
    payment.do_click(MagentoAdmin.SALE_DATE)
    payment.do_click(MagentoAdmin.GO_TODAY)
    payment.do_click(MagentoAdmin.SUBMIT_INVOICE)




