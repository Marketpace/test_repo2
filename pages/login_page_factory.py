from base.base_page import BasePage
from selenium.webdriver.common.by import By
from pages.external_user_login_page import ExternalUserLoginPage
import os
import configparser







class UILoginPage(BasePage):

    # def __init__(self, driver):
    #     super().__init__(driver)
    #     self.errors = ExternalUserLoginPage(driver)  # <-- додаємо як атрибут


    def login(self, email, password):
        self.do_send_keys(ExternalUserLoginPage.EMAIL, email)
        self.do_send_keys(ExternalUserLoginPage.PASSWORD_EX, password)
        self.do_click(ExternalUserLoginPage.SIGN_IN)


    def get_all_error_messages_login_stores(self):
        messages = self.driver.find_elements(By.CSS_SELECTOR,".mage-error")  # локатор — підлаштуй!
        visible_messages = []

        for msg in messages:
            text = msg.text.strip()
            if text:
                visible_messages.append(text)

        for i, msg in enumerate(visible_messages, start=1):
            print(f"⚠️ Повідомлення {i}: {msg}")

        return visible_messages



    def get_expected_url(self) -> str:
        return self.url.replace("/customer/external/login", "")






