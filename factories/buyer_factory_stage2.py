from factories.abstract_factory import AbstractPageFactory

from pages.login_page_factory import UILoginPage



class UIFactoryStage2(AbstractPageFactory):
    def __init__(self, driver, url):
        print("використовуэмо UI фабрику стейдж2")
        self.driver = driver
        self.url = url

    def get_login_page(self):
        return UILoginPage(self.driver)

    def get_product_form(self):
        return None


