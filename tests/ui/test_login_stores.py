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
from factories.buyer_factory import UIFactory




# os.environ["COUNTRY"] = "pl"  # опціонально, або через .env, або в CI/CD

def test_m_auction_stores(chrome_driver):


    factory = UIFactory(chrome_driver)
    login = factory.get_login_page()
    login.open()
    login.login("6737@ukr.net","Password1")

