import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.auction_page import AssertsAuction
from locators.auction_page_locators import AuctionPageLocators
from locators.seller_dashboard_locators import SellerDashboard
import allure



@allure.epic("Auction Process")
@allure.feature("Auction")
@allure.story("Ставлення ставок")
@allure.severity(allure.severity_level.BLOCKER)
@allure.label("owner", "Grisha")
@allure.tag("regression", "auction")
@allure.description("Тест перевіряє ставлення ставок")



@pytest.mark.auction
@pytest.mark.smoke
@pytest.mark.order(8)
def test_m_auction_bid_failed_autobid(chrome_driver):

    with allure.step("Відкривання браузера"):

        auction = AssertsAuction(chrome_driver, "https://store-stage2.softserveinc.com")
        auction.open()
        time.sleep(3)

    with allure.step("робимо ставку"):
        auction.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
        auction.wait(AuctionPageLocators.TIME_AUCTION)
        auction.auction_name()
        auction.get_curr_bid_one()
        auction.do_send_keys(AuctionPageLocators.BID_INPUT_LOCATOR, auction.get_curr_bid_one())
        auction.do_click(AuctionPageLocators.AUTOBID)

        auction.do_click(AuctionPageLocators.PLACE_BID)
        auction.do_click(AuctionPageLocators.CONFIRM)
        auction.wait(AuctionPageLocators.TIME_AUCTION)

    with allure.step("перевірка ставки"):
        auction.msg_auctions_bid("fail_auto")