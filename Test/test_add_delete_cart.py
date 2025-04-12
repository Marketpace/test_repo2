import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Loger_Config.Logger_Configuration import logger



@pytest.mark.smoke
def test_m_add_to(chrome_driver):

    auction = AssertsAuction(chrome_driver, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
    auction.open()
    auction.do_send_keys(HomePageLocators.Email, "6737@ukr.net")
    auction.do_send_keys(HomePageLocators.PasswordEx, "Password1")
    auction.do_click(HomePageLocators.SignIn)
    time.sleep(3)
    auction.do_click(HomePageLocators.RecentlyAdded4)
    time.sleep(3)

    auction.do_click(ProductPageLocators.AddToCart)
    time.sleep(3)







