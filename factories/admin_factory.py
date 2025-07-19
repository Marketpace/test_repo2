
from pages.admin.login_page import AdminLoginPage
from pages.admin.product_form import AdminProductForm

from factories.abstract_factory import AbstractPageFactory




class AdminFactory(AbstractPageFactory):
    def __init__(self, driver):
        self.driver = driver

    def get_login_page(self):
        return None           # бо немає авторизації

    def get_product_form(self):
        return AdminProductForm(self.driver)


