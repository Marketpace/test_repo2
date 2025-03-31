import time
import pytest
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
import pyautogui


@pytest.mark.smoke
def test_market_ui4(driver_incognito,driver):
    TestAuction2 = AssertsAuction(driver, "https://store-stage2.softserveinc.com")
    TestAuction2.open()
    TestAuction2.do_click(HomePageLocators.RecentlyAdded2)

    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.do_click(AuctionPageLocators.AutoBid)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.success_auctions_autobid()
    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.assert_auctions()
    time.sleep(3)
    pyautogui.hotkey("alt", "tab")
    time.sleep(2)

    TestAuction4 = AssertsAuction(driver_incognito, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
    TestAuction4.open()
    time.sleep(3)
    TestAuction4.do_send_keys(HomePageLocators.Email,"6737@ukr.net")
    TestAuction4.do_send_keys(HomePageLocators.PasswordEx,"Password1")
    TestAuction4.do_click(HomePageLocators.SignIn)
    time.sleep(7)
    TestAuction4.do_click(HomePageLocators.RecentlyAdded2)
    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.success_auctions_bid()
    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.assert_auctions()
    time.sleep(3)
    pyautogui.hotkey("alt", "tab")
    time.sleep(8)

