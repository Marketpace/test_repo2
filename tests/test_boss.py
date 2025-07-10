import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
import pyautogui


@pytest.mark.smoke
def test_market_ui4(driver, driver_incognito):

    TestAuction4 = AssertsAuction(driver_incognito, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
    TestAuction4.open()
    time.sleep(3)
    TestAuction4.do_send_keys(HomePageLocators.Email, "6737@ukr.net")
    TestAuction4.do_send_keys(HomePageLocators.PasswordEx,"Password1")
    TestAuction4.do_click(HomePageLocators.SignIn)

    TestAuction4.do_click(HomePageLocators.RecentlyAdded2)
    TestAuction4.wait(AuctionPageLocators.Time2)
    TestAuction4.auction_name()
    TestAuction4.get_min_bid_one()
    TestAuction4.do_click(AuctionPageLocators.PlaceBid)
    TestAuction4.do_click(AuctionPageLocators.Confirm)
    TestAuction4.wait(AuctionPageLocators.Time2)
    TestAuction4.success_auctions_bid()
    TestAuction4.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction4.assert_auctions()
    TestAuction4.open_new_tab("https://store-stage2.softserveinc.com")

    TestAuction4.do_click(HomePageLocators.Arrow)
    TestAuction4.do_click(HomePageLocators.MyAccount)
    TestAuction4.do_click(AssertsAuction.My_Account_Auction_Bid_Details)

    TestAuction4.auction_bid_my_account()

    TestAuction4.open_new_tab("https://store-stage2.softserveinc.com")

    TestAuction4.switch_to_tab(-1) #на останню відкриту

    TestAuction4.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)

    TestAuction4.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION)

    TestAuction4.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_LIST)

#   TestAuction4.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
    TestAuction4.do_click(AssertsAuction.auction_edit_click_seller_dashboard(driver_incognito))

    TestAuction4.assert_auctions_seller_dashboard_bid()

    pyautogui.hotkey("alt", "tab")




    TestAuction2 = AssertsAuction(driver, "https://store-stage2.softserveinc.com")
    TestAuction2.open()
    TestAuction2.do_click(HomePageLocators.RecentlyAdded2)
    TestAuction2.wait(AuctionPageLocators.Time2)
#   TestAuction2.do_click(AuctionPageLocators.AutoBid)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)
    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.success_auctions_bid()

    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.assert_auctions()

    TestAuction2.open_new_tab("https://store-stage2.softserveinc.com")

    TestAuction2.do_click(HomePageLocators.Arrow)
    TestAuction2.do_click(HomePageLocators.MyAccount)
    TestAuction2.do_click(AssertsAuction.My_Account_Auction_Bid_Details)

    TestAuction2.auction_bid_my_account()

    TestAuction2.open_new_tab("https://store-stage2.softserveinc.com")

    TestAuction2.switch_to_tab(-1)  # на останню відкриту

    TestAuction2.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)

    TestAuction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION)

    TestAuction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_LIST)

#   TestAuction4.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
    TestAuction2.do_click(AssertsAuction.auction_edit_click_seller_dashboard(driver_incognito))

    TestAuction2.assert_auctions_seller_dashboard_bid()

    pyautogui.hotkey("alt", "tab")




    TestAuction4.switch_to_tab(0)

    driver_incognito.refresh()

    TestAuction4.wait(AuctionPageLocators.Time2)
    TestAuction4.get_min_bid_one()

    TestAuction4.do_click(AuctionPageLocators.PlaceBid)
    TestAuction4.do_click(AuctionPageLocators.Confirm)
    TestAuction4.wait(AuctionPageLocators.Time2)
    TestAuction4.success_auctions_bid()                                 # ставить ставку але чогось Failed
    TestAuction4.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction4.assert_auctions()

    TestAuction4.switch_to_tab(1)

    driver_incognito.refresh()

    TestAuction4.auction_bid_my_account()
    TestAuction4.switch_to_tab(2)

    driver_incognito.refresh()

    TestAuction4.assert_auctions_seller_dashboard_bid()
    time.sleep(3)

