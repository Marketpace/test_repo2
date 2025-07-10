import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
import pyautogui


@pytest.mark.regression
def test_m_auction_autobid_user2_bid_autobid(driver, driver_incognito):
    auction = AssertsAuction(driver_incognito, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
    auction.open()
    time.sleep(3)
    auction.do_send_keys(HomePageLocators.Email, "6737@ukr.net")
    auction.do_send_keys(HomePageLocators.PasswordEx, "Password1")
    auction.do_click(HomePageLocators.SignIn)

    auction.do_click(HomePageLocators.RecentlyAdded2)
    auction.wait(AuctionPageLocators.Time2)
    auction.auction_name()
    auction.do_click(AuctionPageLocators.AutoBid)
    auction.get_min_bid_one()
    auction.do_click(AuctionPageLocators.PlaceBid)
    auction.do_click(AuctionPageLocators.Confirm)
    auction.wait(AuctionPageLocators.Time2)
    auction.success_auctions_autobid()
    auction.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    auction.assert_auctions()
    auction.open_new_tab("https://store-stage2.softserveinc.com")
    auction.do_click(HomePageLocators.Arrow)
    auction.do_click(HomePageLocators.MyAccount)
    auction.do_click(AssertsAuction.My_Account_Auction_Bid_Details)
    auction.auction_bid_my_account()
    auction.open_new_tab("https://store-stage2.softserveinc.com")
    auction.switch_to_tab(-1)  # на останню відкриту
    auction.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)
    auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION)
    auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_LIST)
    #   auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
    auction.do_click(AssertsAuction.auction_edit_click_seller_dashboard(driver_incognito))
    auction.assert_auctions_seller_dashboard_bid()
    pyautogui.hotkey("alt", "tab")

    auction2 = AssertsAuction(driver, "https://store-stage2.softserveinc.com")
    auction2.open()
    auction2.do_click(HomePageLocators.RecentlyAdded2)
    auction2.wait(AuctionPageLocators.Time2)
    auction2.get_min_bid_one()
    auction2.do_click(AuctionPageLocators.PlaceBid)
    auction2.do_click(AuctionPageLocators.Confirm)
    auction2.wait(AuctionPageLocators.Time2)
    auction2.success_auctions_bid()
    auction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    auction2.assert_auctions()
    auction2.open_new_tab("https://store-stage2.softserveinc.com")
    auction2.do_click(HomePageLocators.Arrow)
    auction2.do_click(HomePageLocators.MyAccount)
    auction2.do_click(AssertsAuction.My_Account_Auction_Bid_Details)
    auction2.auction_bid_my_account()
    auction2.open_new_tab("https://store-stage2.softserveinc.com")
    auction2.switch_to_tab(-1)  # на останню відкриту
    auction2.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)
    auction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION)
    auction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_LIST)
    #   auction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
    auction2.do_click(AssertsAuction.auction_edit_click_seller_dashboard(driver_incognito))
    auction2.assert_auctions_seller_dashboard_bid()
    pyautogui.hotkey("alt", "tab")

    auction.switch_to_tab(0)
    driver_incognito.refresh()
    auction.wait(AuctionPageLocators.Time2)
    auction.do_click(AuctionPageLocators.AutoBid)
    auction.get_min_bid_one()
    auction.do_click(AuctionPageLocators.PlaceBid)
    auction.do_click(AuctionPageLocators.Confirm)
    auction.wait(AuctionPageLocators.Time2)
    auction.success_auctions_autobid()  # ставить ставку але чогось Failed
    auction.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    auction.assert_auctions()
    auction.switch_to_tab(1)
    driver_incognito.refresh()
    auction.auction_bid_my_account()
    auction.switch_to_tab(2)
    driver_incognito.refresh()
    auction.assert_auctions_seller_dashboard_bid()
    time.sleep(3)

