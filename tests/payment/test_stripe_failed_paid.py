import time

import allure
import pytest
from Utils.json_reader import load_json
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
# Має виконуватись другим
def test_m_stripe_failed_paid(chrome_driver):
    data = load_json("shipping_data_poland.json")
    data_stripe = load_json("payment_data_stripe_decline.json")

    with allure.step("Відкривання браузера"):
        payment = PaymentPage(
            chrome_driver, "https://store-stage2.softserveinc.com/en_PL/")
        payment.open()
        time.sleep(1)

    with allure.step("Додавання до карти і заповення Shipping сторінки"):
        payment.do_click(HomePageLocators.RECENTLY_ADDED_PL)
        #   payment.payment_name()
        payment.do_click(ProductPageLocators.ADD_TO_CART_SECOND)
        payment.wait_for_spinner_to_disappear(
            ProductPageLocators.SPINNER_MINI_CART)
        payment.do_click(ProductPageLocators.MINI_CART)
        payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

        payment.fill_shipping_details(data, "PL")

        time.sleep(5)
        payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
        payment.do_click(ShippingPageLocators.NEXT)
        payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
        time.sleep(5)
        payment.do_click(PaymentPageLocators.CHECKBOX_STRIPE)
        payment.wait_for_spinner_to_disappear(
            PaymentPageLocators.SPINNER_CHECKOUT)
        payment.do_click(PaymentPageLocators.PLACE_ORDER2)
        time.sleep(50)

    with allure.step("Заповнення даних оплати"):
        payment.do_click(BankPageLocators.STRIPE_CARD)
        payment.fill_payment("stripe", data_stripe)

        payment.do_click(BankPageLocators.STRIPE_SUBMIT)

    with allure.step("Перевірка статусів"):
        payment.open_new_tab("https://store-stage2.softserveinc.com/en_PL/")
        time.sleep(5)
        payment.do_click(HomePageLocators.ARROW)
        payment.do_click(HomePageLocators.MYACCOUNT)
        payment.do_click(SellerDashboard.MY_ORDERS)

        payment.assert_status(
            MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Stripe Failed")
        payment.do_click(MyAccountPage.VIEW_ORDER)
        payment.do_click(MyAccountPage.Pay_Order)

    with allure.step("Заповнення даних оплати"):
        time.sleep(50)
        payment.do_click(BankPageLocators.STRIPE_CARD)
        payment.fill_payment("stripe", data_stripe)
        payment.do_click(BankPageLocators.STRIPE_SUBMIT)
        time.sleep(5)

    with allure.step("Перевірка статусів"):
        payment.do_click(HomePageLocators.ARROW)
        payment.do_click(HomePageLocators.MYACCOUNT)
        payment.do_click(SellerDashboard.MY_ORDERS)
        payment.assert_status(
            MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Stripe Pay Paid")
        payment.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
        payment.assert_status(
            SellerDashboard.SELLER_DASHBOARD_ORDER_STATUS, "Stripe Pay Paid")
        time.sleep(7)
