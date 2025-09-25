from selenium.webdriver.common.by import By
from base.base_page import BasePage
from pages.footer_page import FooterPage


class ShippingAndPaymentPage(BasePage):

    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.page2 = FooterPage(driver, url)

    def get_all_validation_messages(self):
        # шукаємо всі повідомлення з помилками
        messages = self.driver.find_elements(By.CSS_SELECTOR, ".field-error")
        visible_messages = []

        for msg in messages:
            text = msg.text.strip()
            if text:
                visible_messages.append(text)

        for i in range(len(visible_messages)):
            print(f"⚠️ Повідомлення {i + 1}: {visible_messages[i]}")

        return visible_messages
