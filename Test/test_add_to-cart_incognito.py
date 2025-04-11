import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Pages.ProductPageLocators import ProductPageLocators




@pytest.mark.smoke
def test_m_add_to(driver_incognito):

    auction = AssertsAuction(driver_incognito, "https://store-stage2.softserveinc.com/en_UA/customer/external/login")
    auction.open()
    auction.do_send_keys(HomePageLocators.Email, "6737@ukr.net")
    auction.do_send_keys(HomePageLocators.PasswordEx, "Password1")
    auction.do_click(HomePageLocators.SignIn)
    time.sleep(3)
    auction.do_click(HomePageLocators.RecentlyAdded4)
    time.sleep(3)
    auction.do_click(ProductPageLocators.AddToCart)
    time.sleep(3)

    driver_incognito.delete_all_cookies()
    driver_incognito.execute_script("window.localStorage.clear();")
    driver_incognito.execute_script("window.sessionStorage.clear();")
    driver_incognito.execute_cdp_cmd('Storage.clearDataForOrigin', {
        "origin": "https://store-stage2.softserveinc.co",
        "storageTypes": "all"
    })
    driver_incognito.execute_cdp_cmd('Network.clearBrowserCookies', {})
    driver_incognito.quit()

    time.sleep(3)




