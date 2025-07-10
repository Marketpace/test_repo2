import time
import pytest
from selenium.webdriver.common.by import By
from Pages.HomePageLocators import HomePageLocators
from Functions.AssertsAuction import AssertsAuction
from Pages.AuctionPageLocators import AuctionPageLocators
from Pages.ProductPageLocators import ProductPageLocators




@pytest.mark.smoke
def test_m_open_product(chrome_driver):

    test_driver = chrome_driver

    auction = AssertsAuction(test_driver, "https://store-stage2.softserveinc.com")
    auction.open()
    time.sleep(3)
    auction.do_click(HomePageLocators.RecentlyAdded4)
    time.sleep(3)
    auction.do_click(ProductPageLocators.AddToCart)
    time.sleep(3)

    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear();")
    driver.execute_script("window.sessionStorage.clear();")
    driver.execute_cdp_cmd('Storage.clearDataForOrigin', {
        "origin": "https://store-stage2.softserveinc.co",
        "storageTypes": "all"
    })
    driver.execute_cdp_cmd('Network.clearBrowserCookies', {})

    time.sleep(3)

    # Чистить всю інформацію для сайту з вказаного origin: cookies localStorage sessionStorage IndexedDB cacheStorage WebSQL (якщо використовується) Це еквівалентно діям користувача, який вручну заходить у Chrome DevTools → Application → Clear storage → і ставить усі галочки.
