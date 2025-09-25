import os
from selenium import webdriver
import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.auction_page import AssertsAuction
from locators.auction_page_locators import AuctionPageLocators
from locators.seller_dashboard_locators import SellerDashboard
from locators.magento_admin_locators import MagentoAdmin
from factories.buyer_factory_stage2 import UIFactoryStage2
from pages.external_user_login_page import ExternalUserLoginPage
from factory_loader import get_factory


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

    factory = get_factory(chrome_driver)
    login_stores = factory.get_login_page()
    login_stores.open()
    login_stores.login(username, password)
    # expected_url = login_stores.get_expected_url()
    expected_url = "https://store-stage2.softserveinc.com/en_UA/"
    login_url = chrome_driver.current_url

    if expected_result:
        assert chrome_driver.current_url == expected_url, "неправильний логін"

    else:
        assert chrome_driver.current_url == login_url, "помилки"

        time.sleep(3)
        actual_errors = login_stores.get_all_error_messages_login_stores()
        print(f"\n✅ Очікувані помилки: {expected_errors}")
        print(f"✅ Отримані помилки: {actual_errors}")
        assert actual_errors == expected_errors, "❌ Помилки не збігаються з очікуваними!"
        time.sleep(3)
