import pytest

from base.base_page import BasePage
import time
from locators.shipping_page_locators import ShippingPageLocators
from pages.payment_page import PaymentPage
from pages.external_user_login_page import ExternalUserLoginPage


# Використовуємо parametrize для перевірки логінів та паролів
@pytest.mark.parametrize("username, password, expected_result, expected_errors", [
    ("6737@ukr.net", "Password1", True, ""),  # валідний користувач
    # ("qqq@ukr.net", "456", False,["The account sign-in was incorrect or your account is disabled temporarily. Please wait and try again later."]),  # невалідний користувач
    ("furafh12+311@gmail.com", "Demo1234!", True, ""),  # валідний користувач
    # невалідний користувач
    ("2", "Password1", False, [
     "Please enter a valid email address (Ex: johndoe@domain.com)."]),
    # неневалідний користувач
    ("6737@ukr.net", "", False, ["This is a required field."])
])
def test_login(username, password, expected_result, chrome_driver, expected_errors):
    # Логіка тесту
    # треба подумати з якого калсу створити
    login_page = ExternalUserLoginPage(
        chrome_driver, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
    login_page.open()
    time.sleep(3)
    login_page.do_send_keys(ExternalUserLoginPage.EMAIL, username)
    login_page.do_send_keys(ExternalUserLoginPage.PASSWORD_EX, password)
    login_page.do_click(ExternalUserLoginPage.SIGN_IN)

    expected_url = "https://store-stage2.softserveinc.com/en_UA/"

    login_url = "https://store-stage2.softserveinc.com/en_UA/customer/external/login"

    if expected_result:
        assert chrome_driver.current_url == expected_url, "неправильний логін"

    else:
        assert chrome_driver.current_url == login_url, "помилки"

        time.sleep(3)
        actual_errors = login_page.get_all_error_messages_login()
        print(f"\n✅ Очікувані помилки: {expected_errors}")
        print(f"✅ Отримані помилки: {actual_errors}")
        assert actual_errors == expected_errors, "❌ Помилки не збігаються з очікуваними!"
        time.sleep(3)

        # не знаходить тут локатор з повідомленням - The account sign-in was incorrect
