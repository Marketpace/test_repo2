from selenium.webdriver.common.by import By
from base.base_page import BasePage
from locators.home_page_locators import HomePageLocators
from locators.auction_page_locators import AuctionPageLocators
from selenium.common.exceptions import NoSuchElementException
from locators.payment_page_locators import PaymentPageLocators
from locators.product_page_locators import ProductPageLocators
from locators.shipping_page_locators import ShippingPageLocators
import time
from pages.footer_page import FooterPage



class ExternalUserLoginPage(BasePage):

    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.page2 = FooterPage(driver, url)


    # Локатори
    EMAIL = (By.CSS_SELECTOR, "#email")
    PASSWORD_EX = (By.XPATH, "/html/body/div[3]/main/div/div/div[2]/div/div[2]/form/fieldset/div[2]/div/input")
    SIGN_IN = (By.CSS_SELECTOR, '#login-form > fieldset > div.actions-toolbar')



    def get_all_error_messages_login(self):
        messages = self.driver.find_elements(By.CSS_SELECTOR,".mage-error")  # локатор — підлаштуй!
        visible_messages = []

        for msg in messages:
            text = msg.text.strip()
            if text:
                visible_messages.append(text)

        for i, msg in enumerate(visible_messages, start=1):
            print(f"⚠️ Повідомлення {i}: {msg}")

        return visible_messages




