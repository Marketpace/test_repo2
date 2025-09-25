import time
from locators.home_page_locators import HomePageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
from pages.shipping_and_payment_page import ShippingAndPaymentPage

# Параметризація для різних варіантів
test_data = [
    ("John", "Doe", "+123456789", False),
    ("Микола", "Петрович", "0938291789", True),  # Вірний формат
    # Ім’я кирилицею, валідний телефон
    ("Іван", "Петров", "+1234567890", True),
    ("John", "Doe", "+123456789", False),  # Телефон на одну цифру менше
    # ("John", "Doe", "+12345678901", False),       # Телефон на одну цифру більше
    # ("John1", "Doe", "+1234567890", False),       # Ім’я з цифрою (не має бути валідним)
    # ("Ivan", "Petrov", "+12abc4567890", False),  # Телефон з літерними символами
]


def test_shipping(chrome_driver):
    shipment = ShippingAndPaymentPage(
        chrome_driver, "https://store-stage2.softserveinc.com")
    shipment.open()
    time.sleep(3)

    shipment.do_click(HomePageLocators.RECENTLY_ADDED_FORTH)
    time.sleep(8)
    shipment.do_click(ProductPageLocators.ADD_TO_CART)
    time.sleep(3)
    shipment.do_click(ProductPageLocators.MINI_CART)
    shipment.do_click(ProductPageLocators.PROCEED_TO_CHECKOUT)

    for name, surname, phone, is_valid in test_data:

        shipment.do_send_keys(ShippingPageLocators.FIRST_NAME, name)
        shipment.do_send_keys(ShippingPageLocators.LAST_NAME, surname)
        shipment.do_send_keys(ShippingPageLocators.PHONE_NUMBER, phone)

        shipment.do_click(ShippingPageLocators.FROM_THE_OFFICE)
        time.sleep(10)
        shipment.do_click(ShippingPageLocators.NEXT)
        shipment.do_click(ShippingPageLocators.RECEPIENT_DETAILS_NEXT)

        time.sleep(10)

        if is_valid:
            # Перевіряємо, що ми залишилися на тій самій сторінці
            assert "payment" in chrome_driver.current_url
            chrome_driver.back()
            time.sleep(3)
            shipment.do_click(ShippingPageLocators.EDIT)

        else:
            assert "shipping" in chrome_driver.current_url
            time.sleep(1)
            shipment.do_click(ShippingPageLocators.EDIT)

            errors = shipment.get_all_validation_messages()
            assert errors, "❌ Очікували повідомлення про помилки, але жодного не знайдено!"

    shipment.do_click(ProductPageLocators.MINI_CART)
    shipment.do_click(ProductPageLocators.DELETE_FROM_CART)
    time.sleep(1)