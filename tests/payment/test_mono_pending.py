import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.payment_page import PaymentPage
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from locators.bank_page_locators import BankPageLocators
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

@pytest.mark.repeat(0)
def test_m_mono_pending(chrome_driver):
    data = load_json("shipping_data_ukraine.json")

    with allure.step("Відкривання браузера"):
        payment = PaymentPage(chrome_driver, "https://store-stage2.softserveinc.com")
        payment.open()

    with allure.step("Додавання до карти і заповення Shipping сторінки"):
        payment.do_click1(HomePageLocators.RECENTLY_ADDED_SECOND)
#   payment.payment_name()
        payment.do_click1(ProductPageLocators.ADD_TO_CART_LOOP)

        payment.wait_for_spinner_to_disappear(ProductPageLocators.SPINNER_MINI_CART)
        payment.do_click1(ProductPageLocators.MINI_CART_LOOP)
        payment.do_click1(ProductPageLocators.PROCEED_TO_CHECKOUT)


        payment.fill_shipping_details(data, "UA")

        payment.do_click1(ShippingPageLocators.FROM_THE_OFFICE)
        payment.do_click1(ShippingPageLocators.NEXT)
        payment.do_click1(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
        payment.do_click1(PaymentPageLocators.CHECKBOX_MONOPAY)
        payment.wait_for_spinner_to_disappear(PaymentPageLocators.SPINNER_CHECKOUT)


    #payment.do_click1(PaymentPageLocators.PLACE_ORDER_LOOP)
    with allure.step("Перевірка статусів"):
        payment.open_new_tab("https://store-stage2.softserveinc.com")


        payment.do_click1(HomePageLocators.ARROW)
        payment.do_click1(HomePageLocators.MYACCOUNT)
        payment.do_click1(SellerDashboard.MY_ORDERS)

        payment.assert_status(MyAccountPage.MY_ACCOUNT_ORDER_STATUS, "Mono Pay Pending")
        #payment.nova_poshta_shipped()
        payment.do_click1(PaymentPage.SELLER_DASHBOARD_LINK)
        payment.assert_status(SellerDashboard.SELLER_DASHBOARD_ORDER_STATUS, "Mono Pay Pending")
        #payment.mono_paid_assert_seller()


