from factories.abstract_factory import AbstractPageFactory

from pages.login_page_factory import UILoginPage



class UIFactory(AbstractPageFactory):
    def __init__(self, driver):
        self.driver = driver

    def get_login_page(self):
        return UILoginPage(self.driver)

    def get_product_form(self):
        return None


