
import time
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertOrderStatus import AssertOrderStatus


def test_market_ui8(driver):
    TestAuction2 = AssertOrderStatus(driver, "https://store-stage2.softserveinc.com")
    TestAuction2.open()
    time.sleep(1)
    TestAuction2.do_click(AssertOrderStatus.SELLER_DASHBOARD_LINK)
    time.sleep(8)
    TestAuction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION)
    time.sleep(2)
    TestAuction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_LIST)
    time.sleep(2)
    TestAuction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
    time.sleep(2)
