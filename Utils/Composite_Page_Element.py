from base.base_page import BasePage
from selenium.webdriver.common.by import By
import time
from locators.Admin import Admin



class ProductForm(BasePage):


    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.driver = driver
        self.url = url
        self.name_input = (By.NAME, "product[name]")                   # 🔄 Заміни на реальні Magento локатори
        self.name_analytic = (By.NAME, "product[analytic_name]")
        self.price_input = (By.NAME, "product[price]")
        self.sku_input = (By.ID, "sku")
        self.save_button = (By.ID, "save")                  # 🔄 або data-ui-id

        self.visibility = (By.NAME, "product[visibility]")
        self.attribute_set_dropdown = (By.XPATH,"/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/div[12]/div[2]/div/div[1]")




    def select_attribute_set(self, label):
        self.do_click(self.attribute_set_dropdown)  # клік по мультиселекту

        # клік по потрібному варіанту
        xpath = f"//span[text()='{label}']/ancestor::div[contains(@class, 'action-menu-item')]"
        element = self.driver.find_element(By.XPATH, xpath)
        element.click()



    def fill_form(self, product):
        if product.name:
            self.do_send_keys(Admin.Name, product.name) # локатор з Admin

        if product.price is not None:
            self.do_send_keys(self.price_input, product.price)

        if product.analytic:
            self.do_send_keys(self.name_analytic, product.analytic)

        if product.sku:
            self.do_send_keys(self.sku_input, product.sku)

        if product.visibility:
            self.do_select(self.visibility,product.visibility)

        if product.AttributeSet:
            self.select_attribute_set(product.AttributeSet)




    def submit(self):
        self.do_click(self.save_button)








