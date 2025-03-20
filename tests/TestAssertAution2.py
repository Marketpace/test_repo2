from Pages.MyAccountPage import MyAccountPage
import time

from Pages.HomePageLocators import HomePageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Functions.NextBidAuction import NextBidAuction
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Functions.AssertsAuctionNoSuper import AssertsAuctionNoSuper

class TestMarketplaceAdmin3:

        def test_market_ui3(self,driver):
            TestAuction2 = AssertsAuction(driver, "https://store-stage2.softserveinc.com") #щоб не підсвічувалось, можна зробити імпорт анотації типів
            TestAuction2.open()
            time.sleep(3)
            TestAuction2.do_click(HomePageLocators.RecentlyAdded2)
            time.sleep(5)
            TestAuction2.assert_auctions()
            time.sleep(5)
