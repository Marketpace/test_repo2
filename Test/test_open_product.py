import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators




@pytest.mark.smoke
def test_m_auction_bid(chrome_driver):

    test_driver = chrome_driver

    auction = AssertsAuction(test_driver, "https://store-stage2.softserveinc.com")
    auction.open()
    time.sleep(3)

    auction.do_click(HomePageLocators.RecentlyAdded2)
    time.sleep(3)