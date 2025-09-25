import time

from applitools.selenium import Eyes, RectangleSize
from selenium.webdriver.common.by import By
from base.base_page import BasePage


class FooterPage(BasePage):
    CONTACT_US = (
        By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(1) > img")
    FEEDBACK = (By.CSS_SELECTOR,
                "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(2) > img")
    SUPPORT = (By.CSS_SELECTOR,
               "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(3) > img")
    FAQ = (
    By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(4) > img")
    PRIVACY_POLICY = (
        By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(2) > a")
    TERMS_AND_CONDITIONS = (
        By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(3) > a")
    COPYRIGHT = (By.CSS_SELECTOR, "/html/body/div[3]/small/span")

    def __init__(self, driver, url):
        super().__init__(driver, url)

    def open_contact(self):
        self.do_click(self.CONTACT_US)

    def open_feedback(self):
        self.do_click(self.FEEDBACK)

    def open_support(self):
        self.do_click(self.SUPPORT)

    def open_faq(self):
        self.do_click(self.FAQ)

    def open_privacy_policy(self):
        self.do_click(self.PRIVACY_POLICY)

    def open_terms_and_conditions(self):
        self.do_click(self.TERMS_AND_CONDITIONS)

    def assert_footer(self, locator: tuple, expected_url: str) -> None:
        pages = [
            "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/dilin/store_id/5",
            "https://store-stage2.softserveinc.com/en_UA/customer/account/",
            "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/furafh12_300_ua/store_id/1",
            "https://store-stage2.softserveinc.com/en_UA/marketplace/products/collection/shop/furafh12_300_ua/store_id/1",
            "https://store-stage2.softserveinc.com/en_UA/"
        ]

        for page in pages:
            self.driver.get(page)
            time.sleep(2)

            self.do_click(locator)
            time.sleep(2)

            current_url = self.driver.current_url
            print(f"🔎 Перехід зі сторінки {page} → {current_url}")

            assert current_url == expected_url, f"❌ URL не збігається: {current_url}"

    def applitools_footer(self, test_name: str, url: str) -> None:
        # Створюємо Applitools Eyes
        eyes = Eyes()
        eyes.api_key = 'j18AoFk9hBcYnun6T24cnLhHIDK1fFHJYTpLWqt106Pgk110'

        # Відкриваємо тест
        eyes.open(
            driver=self.driver,
            app_name="Demo App",
            # 👈 тут передається test_name як параметр
            test_name=test_name,
            viewport_size=RectangleSize(800, 600)
        )

        # Перша сторінка
        time.sleep(3)
        self.driver.get(url)
        eyes.check_window("Головна сторінка")

        # Закриваємо очі (відправка результатів)
        eyes.close()
