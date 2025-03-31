import time

from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators


def test_market_ui6(driver):
    TestAuction2 = AssertsAuction(driver, "https://store-stage2.softserveinc.com")
    TestAuction2.open()
    TestAuction2.do_click(HomePageLocators.RecentlyAdded2)

    TestAuction2.wait(AuctionPageLocators.Time2)

    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    time.sleep(3)
    TestAuction2.success_auctions_bid()
    time.sleep(2)

    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.assert_auctions()
    time.sleep(2)

    TestAuction2.do_click(AuctionPageLocators.AutoBid)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    time.sleep(3)
    TestAuction2.success_auctions_autobid()
    time.sleep(1)

    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.assert_auctions()
    time.sleep(2)


