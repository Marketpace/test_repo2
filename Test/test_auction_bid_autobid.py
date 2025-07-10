import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators



@pytest.mark.regression
def test_m_auction_bid_autobid(driver):

    auction = AssertsAuction(driver, "https://store-stage2.softserveinc.com")
    auction.open()
    time.sleep(3)

    auction.do_click(HomePageLocators.RecentlyAdded2)
    auction.wait(AuctionPageLocators.Time2)
    auction.auction_name()
    auction.get_min_bid_one()
    auction.do_click(AuctionPageLocators.PlaceBid)
    auction.do_click(AuctionPageLocators.Confirm)
    auction.wait(AuctionPageLocators.Time2)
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
    auction.switch_to_tab(-1)                                         #на останню відкриту
    auction.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)
    auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION)
    auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_LIST)
#   auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
    auction.do_click(AssertsAuction.auction_edit_click_seller_dashboard(driver))
    auction.assert_auctions_seller_dashboard_bid()
    time.sleep(3)