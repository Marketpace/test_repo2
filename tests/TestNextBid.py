from Pages.MyAccountPage import MyAccountPage
import time

from Pages.HomePageLocators import HomePageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Functions.NextBidAuction import NextBidAuction
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Functions.AssertsAuctionNoSuper import AssertsAuctionNoSuper


class TestMarketplaceAdmin2:

        def test_market_ui2(self,driver):
            TestAuction3 = NextBidAuction(driver, "https://store-stage2.softserveinc.com")
            TestAuction3.open()
            time.sleep(3)
            TestAuction3.do_click(HomePageLocators.RecentlyAdded2)
            time.sleep(5)
            TestAuction3.get_min_bid_one()
            time.sleep(5)


