import time

import allure
import pytest
from locators.bank_page_locators import BankPageLocators
from locators.home_page_locators import HomePageLocators
from locators.my_account_page_locators import MyAccountPage
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.seller_dashboard_locators import SellerDashboard
from locators.shipping_page_locators import ShippingPageLocators
from pages.payment_page import PaymentPage


@allure.epic("Payment Process")
@allure.feature("MonoPayment")
@allure.story("Оплата карткою Visa")
@allure.severity(allure.severity_level.BLOCKER)
@allure.label("owner", "Grisha")
@allure.tag("regression", "payment")
@allure.description("Тест перевіряє успішну оплату монопей")
@pytest.mark.regression  # Цей тест входить у групу regression
@pytest.mark.smoke  # І водночас у групу smoke
def test_m_mono_failed_paid(driver):
    with allure.step("Відкривання браузера"):
        payment = PaymentPage(driver, "https://store-stage2.softserveinc.com")
        payment.open()
        time.sleep(3)

    with allure.step("Додавання до карти і заповення Shipping сторінки"):
        payment.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
        #   payment.payment_name()
        payment.do_click(ProductPageLocators.ADD_TO_CART)
        payment.wait_for_spinner_to_disappear(
            ProductPageLocators.SPINNER_MINI_CART)
        payment.do_click(ProductPageLocators.MINI_CART)
        payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

        payment.do_send_keys(ShippingPageLocators.FIRST_NAME, "Петро")
        payment.do_send_keys(ShippingPageLocators.MIDDLE_NAME, "Миколайович")
        payment.do_send_keys(ShippingPageLocators.LAST_NAME, "Шевченко")
        payment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")
        payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
        payment.do_click(ShippingPageLocators.NEXT)
        payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
        payment.do_click(PaymentPageLocators.CHECKBOX_MONOPAY)
        payment.wait_for_spinner_to_disappear(
            PaymentPageLocators.SPINNER_CHECKOUT)
        payment.do_click(PaymentPageLocators.PLACE_ORDER)

    with allure.step("Заповнення даних оплати"):
        payment.do_send_keys(
            BankPageLocators.M0N0_CART_NUMBER, "4111111111111111", 5)
        payment.do_send_keys(BankPageLocators.MONO_DATE, "1227", 5)
        payment.do_send_keys(BankPageLocators.MONO_CVV, "789", 5)
        payment.do_click(BankPageLocators.MONO_SUBMIT)
        payment.do_click(BankPageLocators.MONO_CANCEL)
        payment.do_click(BankPageLocators.MONO_CONTINUE)

    with allure.step("Перевірка статусів"):
        payment.do_click(HomePageLocators.ARROW)
        payment.do_click(HomePageLocators.MYACCOUNT)
        payment.do_click(SellerDashboard.MY_ORDERS)
        time.sleep(3)
        payment.assert_status(
            MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Mono Pay Failed")
        payment.do_click(MyAccountPage.VIEW_ORDER)
        payment.do_click(MyAccountPage.Pay_Order)

    with allure.step("Заповнення даних оплати"):
        payment.do_send_keys(
            BankPageLocators.M0N0_CART_NUMBER, "4111111111111111", 5)
        payment.do_send_keys(BankPageLocators.MONO_DATE, "1227", 5)
        payment.do_send_keys(BankPageLocators.MONO_CVV, "789", 5)
        payment.do_click(BankPageLocators.MONO_SUBMIT)
        payment.do_click(BankPageLocators.MONO_OK)
        payment.do_click(BankPageLocators.MONO_CONTINUE)

    with allure.step("Перевірка статусів"):
        payment.do_click(HomePageLocators.ARROW)
        payment.do_click(HomePageLocators.MYACCOUNT)
        payment.do_click(SellerDashboard.MY_ORDERS)
        payment.assert_status(
            MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Mono Pay Paid")
        payment.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
        payment.assert_status(
            SellerDashboard.SELLER_DASHBOARD_ORDER_STATUS, "Mono Pay Paid")
        time.sleep(7)
