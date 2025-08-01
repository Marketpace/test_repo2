import time
import pytest
from selenium.webdriver.common.by import By
import base.base_page
from locators.home_page_locators import HomePageLocators
from pages.payment_page import PaymentPage
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from Utils.json_reader import load_json
from locators.bank_page_locators import BankPageLocators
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
@pytest.mark.order(2)        # Має виконуватись другим
def test_m_mono_paid(chrome_driver):

    data = load_json("shipping_data_ukraine.json")
    data_mono = load_json("payment_data_monopay.json")

    with allure.step("Відкривання браузера"):
        payment = PaymentPage(chrome_driver, "https://store-stage2.softserveinc.com")
        payment.open()

    with allure.step("Додавання до карти і заповення Shipping сторінки"):
        time.sleep(3)
        payment.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
    #   payment.payment_name()
        payment.do_click(ProductPageLocators.ADD_TO_CART)
        payment.wait_for_spinner_to_disappear(ProductPageLocators.SPINNER_MINI_CART)
        payment.do_click(ProductPageLocators.MINI_CART)
        payment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

        time.sleep(3)
        payment.fill_shipping_details(data, "UA")

        payment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
        payment.do_click(ShippingPageLocators.NEXT)
        payment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
        payment.do_click(PaymentPageLocators.CHECKBOX_MONOPAY)
        payment.wait_for_spinner_to_disappear(PaymentPageLocators.SPINNER_CHECKOUT)
        payment.do_click(PaymentPageLocators.PLACE_ORDER)


    with allure.step("Заповнення даних оплати"):
        payment.fill_payment("mono",data_mono)

        payment.do_click(BankPageLocators.MONO_SUBMIT)
        payment.do_click(BankPageLocators.MONO_OK)
        payment.do_click(BankPageLocators.MONO_CONTINUE)

    with allure.step("Перевірка статусів"):
        payment.do_click(HomePageLocators.ARROW)
        payment.do_click(HomePageLocators.MYACCOUNT)
        payment.do_click(SellerDashboard.MY_ORDERS)
        time.sleep(3)
        payment.assert_status(MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Mono Pay Paid")
        payment.do_click(PaymentPage.SELLER_DASHBOARD_LINK)
        payment.assert_status(SellerDashboard.SELLER_DASHBOARD_ORDER_STATUS, "Mono Pay Paid")
        time.sleep(7)




