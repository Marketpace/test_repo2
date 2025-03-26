import time

from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators


def test_market_ui7(driver):
    TestAuction2 = AssertsAuction(driver, "https://store-stage2.softserveinc.com")
    TestAuction2.open()
    TestAuction2.do_click(HomePageLocators.RecentlyAdded2)
    time.sleep(2)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    time.sleep(7)

    TestAuction2.do_click(AuctionPageLocators.AutoBid)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    time.sleep(7)

    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)
    time.sleep(8)
    TestAuction2.assert_auctions()
    time.sleep(5)
