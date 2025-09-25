import time
import pytest
from locators.home_page_locators import HomePageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from pages.payment_page import PaymentPage


# Параметризація для різних варіантів
@pytest.mark.parametrize("name, surname, phone, is_valid, expected_errors",

                         [("Микола", "Петрович", "0938291789", True, ""),  # Вірний формат
                          # Ім’я кирилицею, валідний телефон
                          ("Іван", "Петров", "+1234567890",
                           False, "phone not valid"),
                          # ("John", "Doe", "+123456789", False),         # Телефон на одну цифру менше
                          # ("John", "Doe", "+12345678901", False),       # Телефон на одну цифру більше
                          # ("John1", "Doe", "+1234567890", False),       # Ім’я з цифрою (не має бути валідним)
                          # ("Ivan", "Petrov", "+12abc4567890", False),  # Телефон з літерними символами
                          ])
def test_shipping_parametrize(name, surname, phone, is_valid, expected_errors, chrome_driver2):
    # Виконуємо тестування на сторінці
    shipment = PaymentPage(
        chrome_driver2, "https://store-stage2.softserveinc.com")
    shipment.open()
    time.sleep(3)

    shipment.do_click(HomePageLocators.RECENTLY_ADDED_FORTH)
    time.sleep(8)
    shipment.do_click(ProductPageLocators.ADD_TO_CART)
    time.sleep(3)
    shipment.do_click(ProductPageLocators.MINI_CART)
    shipment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    time.sleep(8)
    shipment.do_send_keys(ShippingPageLocators.FIRST_NAME, name)
    shipment.do_send_keys(ShippingPageLocators.LAST_NAME, surname)
    shipment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, phone)

    shipment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
    time.sleep(10)
    shipment.do_click(ShippingPageLocators.NEXT)
    shipment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)

    time.sleep(10)
    # Перевіряємо результат
    if is_valid:
        # Перевіряємо, що ми залишилися на тій самій сторінці
        # Якщо на тій самій сторінці, у URL має бути "registration"
        assert "payment" in chrome_driver2.current_url
        chrome_driver2.back()
        time.sleep(3)

    else:
        # Якщо невалідний, перевіряємо, що на сторінці є повідомлення про помилку
        # Якщо не валідний, на сторінці має бути "Error"
        assert "shipping" in chrome_driver2.current_url
