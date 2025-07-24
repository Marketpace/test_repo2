from selenium.webdriver.common.by import By
from base.base_page import BasePage
from locators.home_page_locators import HomePageLocators
from locators.auction_page_locators import AuctionPageLocators
from selenium.common.exceptions import NoSuchElementException
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
import time
from pages.footer_page import FooterPage
from locators.mono_payment_page import MonoPaymentPage
from typing import Tuple

class AssertOrderStatus(BasePage):

    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.page2 = FooterPage(driver, url)


    # Локатори
    MY_ACCOUNT_ORDER_STATUS = (By.XPATH, "/html/body/div[3]/main/div[2]/div[1]/div[3]/table/tbody/tr[1]/td[4]")
    MY_ACCOUNT_ORDER_STATUS2 = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button")
    MY_ACCOUNT_ORDER_STATUS3 = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button")

    SELLER_DASHBOARD_LINK = (By.XPATH, "//*[text()='Seller Dashboard']")
#   SELLER_DASHBOARD_LINK = (By.XPATH,""/html/body/div[3]/header/div[1]/div/ul/li[3]/a"")

    SELLER_DASHBOARD_ORDER_STATUS = (By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[3]/table/tbody/tr[1]/td[11]/div")
    MY_ORDERS = (By.CSS_SELECTOR, "#block-collapsible-nav > ul > li:nth-child(2) > a")

    NEXT_PER_PAGE = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[2]/button[2]")
    PREVIOUS_PER_PAGE = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[2]/button[1]")


    def pending_assert(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Pending")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def mono_paid_assert(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Paid")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def mono_failed_assert(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Failed")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def pending_assert_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Pending")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус селлер дашборді")

    def mono_paid_assert_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Paid")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус селлер дашборді")

    def mono_failed_assert_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Failed")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус в селлер дашборді")

    def nova_poshta_shipped(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("NP Shipped")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def nova_poshta_shipped_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("NP Shipped")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус в селлер дашборді")





    def assert_status(self, locator: Tuple[str, str], expected_text: str) -> None:
        actual = self.driver.find_element(*locator).text.strip()
        assert actual == expected_text, f"❌ Статус '{actual}' не відповідає очікуваному '{expected_text}'"
        print(f"✅ Статус: {actual}")






    def fill_shipping_details(self, data: dict, country: str) -> None:
        country_fields = {
            "UA": ["first_name", "middle_name", "last_name", "phone"],
            "PL": ["first_name", "last_name", "street", "city", "zip", "phone"],
            "BG": ["first_name", "last_name", "street", "city", "zip", "phone", "pin"]
        }

        fields = {
            "first_name": ShippingPageLocators.FIRST_NAME,
            "middle_name": ShippingPageLocators.MIDDLE_NAME,
            "last_name": ShippingPageLocators.LAST_NAME,
            "street": ShippingPageLocators.STREET,
            "city": ShippingPageLocators.CITY,
            "zip": ShippingPageLocators.ZIP,
            "phone": ShippingPageLocators.PHONE_NUMBER,
            "pin": ShippingPageLocators.PIN_BG
        }

        for name in country_fields[country]:
            self.do_send_keys(fields[name], data.get(name, ""))



    def fill_mono_payment(self, data:dict) -> None:
        self.do_send_keys(MonoPaymentPage.CartN, data["cart_number"])
        self.do_send_keys(MonoPaymentPage.Date, data["card_date"])
        self.do_send_keys(MonoPaymentPage.CVV, data["cvv"])


    def fill_stripe_payment(self, data:dict) -> None:
        self.do_send_keys(MonoPaymentPage.STRIPE_CART_NUMBER, data["cart_number"])
        self.do_send_keys(MonoPaymentPage.STRIPE_DATE, data["card_date"])
        self.do_send_keys(MonoPaymentPage.STRIPE_CVV, data["cvv"])
        self.do_send_keys(MonoPaymentPage.STRIPE_CARDHOLDER_NAME, data["cardholder"])


    def fill_wayforpay_payment(self, data:dict) -> None:
        self.do_send_keys(MonoPaymentPage.WAYFORPAY_DATE, data["card_date"])
        self.do_send_keys(MonoPaymentPage.WAYFORPAY_CVV, data["cvv"])




    def fill_shipping_details_old(self, first_name, middle_name, last_name, street, city, zip, phone) -> None:
        self.do_send_keys(ShippingPageLocators.FIRST_NAME, first_name)
        self.do_send_keys(ShippingPageLocators.MIDDLE_NAME, middle_name)
        self.do_send_keys(ShippingPageLocators.LAST_NAME, last_name)
        self.do_send_keys(ShippingPageLocators.STREET, street)
        self.do_send_keys(ShippingPageLocators.CITY, city)
        self.do_send_keys(ShippingPageLocators.ZIP, zip)
        self.do_send_keys(ShippingPageLocators.PHONE_NUMBER, phone)






    def test_steps_by_payment(self) -> None:
        self.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
        #   payment.payment_name()
        self.do_click(ProductPageLocators.ADD_TO_CART)
        time.sleep(3)
        self.do_click(ProductPageLocators.MINI_CART)
        self.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)
        self.do_send_keys(ShippingPageLocators.FIRST_NAME, "Петро")
        self.do_send_keys(ShippingPageLocators.MIDDLE_NAME, "Миколайович")
        self.do_send_keys(ShippingPageLocators.LAST_NAME, "Шевченко")
        self.do_send_keys(ShippingPageLocators.PHONE_NUMBER, "0931122111")
        self.do_click(ShippingPageLocators.FROM_THE_OFFICE)
        self.do_click(ShippingPageLocators.NEXT)
        self.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)
        time.sleep(7)
        self.do_click(PaymentPageLocators.CheckboxMonopay)




    def pending_assert2(self):
        locators = [
            self.MY_ACCOUNT_ORDER_STATUS,
            self.MY_ACCOUNT_ORDER_STATUS2,
            self.MY_ACCOUNT_ORDER_STATUS3
        ]
        for locator in locators:
            try:
                # Знаходимо елемент за локатором
                status_element = self.driver.find_element(*locator)
                status_text = status_element.text.strip()

                # Якщо знайдений статус 'Pending'
                if status_text == "Processing":
                    print(f"Статус знайдений: {status_text}")
                    return  # Тест проходить, якщо знайдено статус

            except NoSuchElementException:
                continue  # Якщо елемент не знайдено, пробуємо наступний локатор
        assert False, "Статус 'Pending' не знайдено на жодному з локаторів.             "  # Якщо статус не знайдений на жодному з локаторів




    def get_all_validation_messages(self):
        messages = self.driver.find_elements(By.CSS_SELECTOR, ".field-error")  # локатор — підлаштуй!
        visible_messages = []

        for msg in messages:
            text = msg.text.strip()
            if text:
                visible_messages.append(text)

        for i, msg in enumerate(visible_messages, start=1):
            print(f"⚠️ Повідомлення {i}: {msg}")

        return visible_messages

