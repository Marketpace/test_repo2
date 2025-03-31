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

    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.success_auctions_bid()
    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.assert_auctions()

    TestAuction2.do_click(AuctionPageLocators.AutoBid)
    TestAuction2.get_min_bid_one()
    TestAuction2.do_click(AuctionPageLocators.PlaceBid)
    TestAuction2.do_click(AuctionPageLocators.Confirm)

    TestAuction2.wait(AuctionPageLocators.Time2)
    TestAuction2.success_auctions_autobid()
    TestAuction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
    TestAuction2.assert_auctions()
    time.sleep(2)


