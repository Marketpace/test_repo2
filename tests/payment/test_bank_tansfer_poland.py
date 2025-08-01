import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import PaymentPage
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from Utils.json_reader import load_json
from locators.seller_dashboard_locators import SellerDashboard
from locators.my_account_page_locators import MyAccountPage
import allure



@allure.epic("Payment Process")
@allure.feature("MonoPayment")
@allure.story("Оплата карткою Visa")
@allure.severity(allure.severity_level.BLOCKER)
@allure.label("owner", "Grisha")
@allure.tag("regression", "payment")
@allure.description("Тест перевіряє успішну оплату монопей")

@pytest.mark.regression      # Цей тест входить у групу regression
@pytest.mark.smoke           # І водночас у групу smoke


def test_m_bank_tansfer_poland(chrome_driver):
    data = load_json("shipping_data_poland.json")
    with allure.step("Відкривання браузера"):

        payment = PaymentPage(chrome_driver, "https://store-stage2.softserveinc.com/en_PL/")
        payment.open()
        time.sleep(1)

    with allure.step("Додавання до карти і заповення Shipping сторінки"):
        payment.do_click(HomePageLocators.RECENTLY_ADDED_PL)
    #   payment.payment_name()
        payment.do_click(ProductPageLocators.ADD_TO_CART_SECOND)
        payment.wait_for_spinner_to_disappear(ProductPageLocators.SPINNER_MINI_CART)
        payment.do_click(ProductPageLocators.MINI_CART)
        payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

        payment.fill_shipping_details(data, "PL")

        time.sleep(5)
        payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
        payment.do_click(ShippingPageLocators.NEXT)
        payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
        time.sleep(5)
        payment.do_click(PaymentPageLocators.CHECKBOX_BANK_TRANSER)
        payment.wait_for_spinner_to_disappear(PaymentPageLocators.SPINNER_CHECKOUT)
        payment.do_click(PaymentPageLocators.PLACE_ORDER2)

    with allure.step("Перевірка статусів"):
        time.sleep(5)
        payment.do_click(HomePageLocators.ARROW)
        payment.do_click(HomePageLocators.MYACCOUNT)
        payment.do_click(SellerDashboard.MY_ORDERS)
        payment.assert_status(MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Pending")
        payment.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
        payment.assert_status(SellerDashboard.SELLER_DASHBOARD_ORDER_STATUS, "Pending")
        time.sleep(7)






