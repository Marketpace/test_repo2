from Pages.MyAccountPage import MyAccountPage
import time
import pytest
from Pages.HomePageLocators import HomePageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Functions.NextBidAuction import NextBidAuction
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Functions.AssertsAuctionNoSuper import AssertsAuctionNoSuper
from Functions.AssertOrderStatus import AssertOrderStatus

class TestMarketplaceAdmin3:

        def test_market_ui8(self,driver):
            TestAuction2 = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
            TestAuction2.open()
            TestAuction2.do_click(HomePageLocators.Arrow)
            time.sleep(1)
            TestAuction2.do_click(HomePageLocators.MyAccount)
            time.sleep(2)
            TestAuction2.do_click(AssertOrderStatus.MY_ORDERS)
            time.sleep(1)
            TestAuction2.pending_assert()
            time.sleep(1)
            TestAuction2.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
            time.sleep(7)
            TestAuction2.mono_paid_assert_seller()
            time.sleep(2)