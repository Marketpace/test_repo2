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
                          ("Іван", "Петров", "+1234567890", False,
                           ["Please enter a valid Ukrainian phone number (e.g., 0992345678)."]),
                          # Телефон на одну цифру менше
                          ("John", "Петров", "+123456789", False, [
                              "Please use Cyrillic!",
                              "Please enter a valid Ukrainian phone number (e.g., 0992345678)."]),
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

    shipment.do_click(ShippingPageLocators.DELIVERY_TO_THE_POST_OFFICE)
    time.sleep(18)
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
        # ✅ Перевірка помилок
        actual_errors = shipment.get_all_validation_messages()

        print(f"\n✅ Очікувані помилки: {expected_errors}")
        print(f"✅ Отримані помилки: {actual_errors}")

        assert actual_errors == expected_errors, "❌ Помилки не збігаються з очікуваними!"