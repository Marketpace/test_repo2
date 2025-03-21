from Pages.MyAccountPage import MyAccountPage
import time
from Pages.AuctionPageLocators import AuctionPageLocators
from Pages.HomePageLocators import HomePageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.MonoPaymentPage import MonoPaymentPage
from Functions.NextBidAuction import NextBidAuction
from Functions.AssertOrderStatus import AssertOrderStatus

class TestMarketplaceAdmin:

        def test_market_ui(self,driver):
            PlaceOrderTest = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
            PlaceOrderTest.open()
            time.sleep(3)
            PlaceOrderTest.do_click(HomePageLocators.RecentlyAdded3)
            time.sleep(2)
            PlaceOrderTest.do_click(ProductPageLocators.AddToCart)
            time.sleep(5)
            PlaceOrderTest.do_click(ProductPageLocators.MiniCart)
            time.sleep(3)
            PlaceOrderTest.do_click(ProductPageLocators.ProceedToCheckout)
            time.sleep(5)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.FirstName, "Петро", "5")
            time.sleep(1)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.MiddleName, "Миколайович", "5")
            time.sleep(1)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.LastName, "Шевченко", "5")
            time.sleep(1)
            PlaceOrderTest.do_send_keys(ShippingPageLocators.PhoneNumber, "0931122111", "5")
            time.sleep(1)
            PlaceOrderTest.do_click(ShippingPageLocators.FromtheOffice)
            time.sleep(1)
            PlaceOrderTest.do_click(ShippingPageLocators.Next)
            time.sleep(2)
            PlaceOrderTest.do_click(ShippingPageLocators.RecepientDetailsNext)
            time.sleep(8)
            PlaceOrderTest.do_click(PaymentPageLocators.CheckboxMonopay)
            time.sleep(4)
            PlaceOrderTest.do_click(PaymentPageLocators.PlaceOrder)
            time.sleep(7)
            PlaceOrderTest.do_send_keys(MonoPaymentPage.CartN,"4111111111111111",5)
            time.sleep(1)
            PlaceOrderTest.do_send_keys(MonoPaymentPage.Date, "1227", 5)
            time.sleep(1)
            PlaceOrderTest.do_send_keys(MonoPaymentPage.CVV, "789", 5)
            time.sleep(1)
            PlaceOrderTest.do_click(MonoPaymentPage.Submit)
            time.sleep(2)
            PlaceOrderTest.do_click(MonoPaymentPage.Ok)
            time.sleep(2)
            PlaceOrderTest.do_click(MonoPaymentPage.Continue)
            time.sleep(5)
            PlaceOrderTest.do_click(HomePageLocators.Arrow)
            time.sleep(1)
            PlaceOrderTest.do_click(HomePageLocators.MyAccount)
            time.sleep(2)
            PlaceOrderTest.do_click(AssertOrderStatus.MY_ORDERS)
            time.sleep(1)
            PlaceOrderTest.mono_paid_assert()
            time.sleep(1)
            PlaceOrderTest.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
            time.sleep(7)
            PlaceOrderTest.mono_paid_assert_seller()
            time.sleep(7)


#/html/body/main/div/div/div[2]/div/div[2]/div/button
#back_to_store_btn
#main > div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div
#main > div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div > button.main-layout--button.m-button-primary
#back_to_store_btn

#div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div > button.main-layout--button.m-button-primary
#div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div > button:nth-child(1)