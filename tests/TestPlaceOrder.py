from Pages.MyAccountPage import MyAccountPage
import time
from Pages.AuctionPageLocators import AuctionPageLocators
from Pages.HomePageLocators import HomePageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Functions.NextBidAuction import NextBidAuction

class TestMarketplaceAdmin:

        def test_market_ui(self,driver):
            PlaceOrderTest = MyAccountPage(driver, "https://store-stage2.softserveinc.com")
            PlaceOrderTest.open()
            time.sleep(10)
            PlaceOrderTest.do_click(HomePageLocators.RecentlyAdded3)
            time.sleep(2)
            PlaceOrderTest.do_click(ProductPageLocators.AddToCart)
            time.sleep(5)
            PlaceOrderTest.do_click(ProductPageLocators.MiniCart)
            time.sleep(3)
            PlaceOrderTest.do_click(ProductPageLocators.ProceedToCheckout)
            time.sleep(5)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.FirstName, "Привет", "5")
            time.sleep(1)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.MiddleName, "Привет", "5")
            time.sleep(1)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.LastName, "Привет", "5")
            time.sleep(1)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.PhoneNumber, "0931122111", "5")
            time.sleep(1)
            PlaceOrderTest.do_click(ShippingPageLocators.FromtheOffice)
            time.sleep(1)
            PlaceOrderTest.do_click(ShippingPageLocators.Next)
            time.sleep(2)
            PlaceOrderTest.do_click(ShippingPageLocators.RecepientDetailsNext)



            time.sleep(7)



