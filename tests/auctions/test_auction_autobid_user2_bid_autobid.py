import time
import pytest
from locators.home_page_locators import HomePageLocators
from pages.auction_page import AssertsAuction
from locators.auction_page_locators import AuctionPageLocators
import pyautogui
from locators.seller_dashboard_locators import SellerDashboard
from locators.magento_admin_locators import MagentoAdmin
import allure



@allure.epic("Auction Process")
@allure.feature("Auction")
@allure.story("Ставлення ставок")
@allure.severity(allure.severity_level.BLOCKER)
@allure.label("owner", "Grisha")
@allure.tag("regression", "auction")
@allure.description("Тест перевіряє ставлення ставок")



@pytest.mark.order(9)
@pytest.mark.auction
@pytest.mark.regression
def test_m_auction_autobid_user2_bid_autobid(chrome_driver, chrome_driver2):


    with allure.step("Відкривання браузера"):
        auction = AssertsAuction(chrome_driver, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
        auction.open()
        time.sleep(3)

    with allure.step("робимо ставку"):
        auction.do_send_keys(HomePageLocators.EMAIL, "6737@ukr.net")
        auction.do_send_keys(HomePageLocators.PASSWORD_EX, "Password1")
        auction.do_click(HomePageLocators.SIGN_IN)

        auction.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)


        auction.wait(AuctionPageLocators.TIME_AUCTION)
        auction.auction_name()
        auction.do_click(AuctionPageLocators.AUTOBID)
        auction.get_curr_bid_one()
        auction.get_min_bid_one()
        auction.do_click(AuctionPageLocators.PLACE_BID)
        auction.do_click(AuctionPageLocators.CONFIRM)
        auction.wait(AuctionPageLocators.TIME_AUCTION)

    with allure.step("перевірка ставки"):
        auction.msg_auctions_bid("auto")
        auction.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
        auction.assert_auctions()
        auction.open_new_tab("https://store-stage2.softserveinc.com")
        auction.do_click(HomePageLocators.ARROW)
        auction.do_click(HomePageLocators.MYACCOUNT)
        auction.do_click(AuctionPageLocators.MY_ACCOUNT_AUCTION_BID_DETAILS)
        auction.auction_bid_my_account()
        auction.open_new_tab("https://store-stage2.softserveinc.com")
        auction.switch_to_tab(-1)  # на останню відкриту
        auction.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)
        auction.do_click(SellerDashboard.SELLER_DASHBOARD_AUCTION)
        auction.do_click(SellerDashboard.SELLER_DASHBOARD_AUCTION_LIST)
        #   auction.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
        auction.do_click(AssertsAuction.auction_edit_click_seller_dashboard(chrome_driver))
        auction.assert_auctions_seller_dashboard_bid()
        auction.open_new_tab("https://store-stage2.softserveinc.com/magento_admin/")
        auction.switch_to_tab(-1)
        auction.do_click(MagentoAdmin.STORES_ADMIN)
        auction.do_click(MagentoAdmin.EMAIL_LOG_ADMIN)
        auction.auction_notification("min")
        pyautogui.hotkey("alt", "tab")


    with allure.step("Відкривання браузера"):
        auction2 = AssertsAuction(chrome_driver2, "https://store-stage2.softserveinc.com")
        auction2.open()

    with allure.step("робимо ставку"):
        auction2.do_click(HomePageLocators.RECENTLY_ADDED_SECOND)
        auction2.wait(AuctionPageLocators.TIME_AUCTION)

        auction2.get_curr_bid_one()
        auction2.get_min_bid_one()
        auction2.do_click(AuctionPageLocators.PLACE_BID)
        auction2.do_click(AuctionPageLocators.CONFIRM)
        auction2.wait(AuctionPageLocators.TIME_AUCTION)

    with allure.step("перевірка ставки"):
        auction2.msg_auctions_bid("success")
        auction2.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
        auction2.assert_auctions()
        auction2.open_new_tab("https://store-stage2.softserveinc.com")
        auction2.do_click(HomePageLocators.ARROW)
        auction2.do_click(HomePageLocators.MYACCOUNT)
        auction2.do_click(AuctionPageLocators.MY_ACCOUNT_AUCTION_BID_DETAILS)
        auction2.auction_bid_my_account()
        auction2.open_new_tab("https://store-stage2.softserveinc.com")
        auction2.switch_to_tab(-1)  # на останню відкриту
        auction2.do_click(HomePageLocators.SELLER_DASHBOARD_LINK)
        auction2.do_click(SellerDashboard.SELLER_DASHBOARD_AUCTION)
        auction2.do_click(SellerDashboard.SELLER_DASHBOARD_AUCTION_LIST)
        #   auction2.do_click(HomePageLocators.SELLER_DASHBOARD_AUCTION_VIEW)
        auction2.do_click(AssertsAuction.auction_edit_click_seller_dashboard(chrome_driver))
        auction2.assert_auctions_seller_dashboard_bid()
        auction2.open_new_tab("https://store-stage2.softserveinc.com/magento_admin/")
        auction2.switch_to_tab(-1)
        auction2.do_click(MagentoAdmin.STORES_ADMIN)
        auction2.do_click(MagentoAdmin.EMAIL_LOG_ADMIN)
        auction2.auction_notification("curr")
        pyautogui.hotkey("alt", "tab")

    with allure.step("перемикаємось на перший браузер"):
        auction.switch_to_tab(0)
        chrome_driver.refresh()
    with allure.step("робимо ставку"):
        auction.wait(AuctionPageLocators.TIME_AUCTION)
        auction.do_click(AuctionPageLocators.AUTOBID)
        auction.get_min_bid_one()
        auction.do_click(AuctionPageLocators.PLACE_BID)
        auction.do_click(AuctionPageLocators.CONFIRM)
        auction.wait(AuctionPageLocators.TIME_AUCTION)

    with allure.step("перевірка ставки"):
        auction.msg_auctions_bid("auto")  # ставить ставку але чогось Failed
        auction.do_click(AuctionPageLocators.AUCTION_DETAILS_TAB)
        auction.assert_auctions()
        auction.switch_to_tab(1)
        chrome_driver.refresh()
        auction.auction_bid_my_account()
        auction.switch_to_tab(2)
        chrome_driver.refresh()
        auction.assert_auctions_seller_dashboard_bid()
        time.sleep(3)
        auction.switch_to_tab(-1)
        chrome_driver.refresh()
        auction.do_click(MagentoAdmin.STORES_ADMIN)
        auction.do_click(MagentoAdmin.EMAIL_LOG_ADMIN)
        auction.auction_notification("min")
