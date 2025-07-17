from base.base_page import BasePage
from selenium.webdriver.common.by import By
import time
from locators.magento_admin_product_locators import MagentoAdminProductLocators




CATEGORY_MAP = {
        "Electronics": (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]/div/div[2]/ul/li/ul/li[3]/div/div"),
        "Desktops": (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]/div/div[2]/ul/li/ul/li[3]/ul/li[1]/div/label"),
        "Laptops":  (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]/div/div[2]/ul/li/ul/li[3]/ul/li[2]/div/label"),
        "Monitors": (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]/div/div[2]/ul/li/ul/li[3]/ul/li[3]/div/label")
    }




class ProductForm(BasePage):


    def __init__(self, driver, url):
        # 1. Ініціалізуємо локатори сторінки
        super().__init__(driver, url)
        self.driver = driver
        self.url = url
        self.name_input = (By.XPATH,"/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/div[2]/div[2]/input")  # 🔄 Заміни на реальні Magento локатори
        self.name_analytic = MagentoAdminProductLocators.ANALYTIC
        self.price_input = MagentoAdminProductLocators.PRICE
        self.sku_input = MagentoAdminProductLocators.SKU
        self.save_button = MagentoAdminProductLocators.SAVE_BUTTON                  # 🔄 або data-ui-id
        self.visibility = MagentoAdminProductLocators.VISIBILITY
        self.legal_entity = MagentoAdminProductLocators.LEGAL_ENTITY
        self.location = MagentoAdminProductLocators.LOCATION
        self.category = MagentoAdminProductLocators.CATEGORY
        self.attribute_set_dropdown = MagentoAdminProductLocators.ATTRIBUTE_SET_DROPDOWN
        self.brand = MagentoAdminProductLocators.BRAND
        self.model = MagentoAdminProductLocators.MODEL
        self.processor = MagentoAdminProductLocators.PROCESSOR
        self.ram = MagentoAdminProductLocators.RAM
        self.type_Of_disk_drive = MagentoAdminProductLocators.TYPE_OF_DISK_DRIVE
        self.ddc = MagentoAdminProductLocators.DDC
        self.screen_resolution = MagentoAdminProductLocators.SCREEN_RESOLUTION
        self.panel_type = MagentoAdminProductLocators.PANEL_TYPE
        self.interfaces = MagentoAdminProductLocators.INTERFACES



    def select_attribute_set(self, label):
        self.do_click(self.attribute_set_dropdown)  # клік по мультиселекту

        # клік по потрібному варіанту
        xpath = f"//span[text()='{label}']/ancestor::div[contains(@class, 'action-menu-item')]"
        element = self.driver.find_element(By.XPATH, xpath)
        element.click()





    def select_category(self, parent_value, child_value):
        self.do_click(self.category)     # клік по мультиселекту

        # Знаходимо батьківський блок (li), в якому є label з текстом parent_value
        if parent_value in CATEGORY_MAP:
            self.do_click(CATEGORY_MAP[parent_value])

        if child_value in CATEGORY_MAP:
            self.do_click(CATEGORY_MAP[child_value])








    def fill_form(self, product):
        if product.name:
            self.do_send_keys(self.name_input, product.name) # локатор з Admin

        if product.price is not None:
            self.do_send_keys(self.price_input, product.price)

        if product.analytic:
            self.do_send_keys(self.name_analytic, product.analytic)

        if product.sku:
            self.do_send_keys(self.sku_input, product.sku)

        if product.visibility:
            self.do_select(self.visibility,product.visibility)

        if product.legal_entity:
            self.do_select(self.legal_entity,product.legal_entity)

        if product.location:
            self.do_select(self.location,product.location)

        if product.category:
            parent_value, child_value = product.category
            self.select_category(parent_value, child_value)

        if product.AttributeSet:
            self.select_attribute_set(product.AttributeSet)

        if product.brand:
            self.do_select(self.brand,product.brand)

        if product.model:
            self.do_send_keys(self.model,product.model)

        if product.processor:
            self.do_send_keys(self.processor,product.processor)

        if product.ram:
            self.do_select(self.ram,product.ram)

        if product.type_Of_disk_drive:
            self.do_select(self.type_Of_disk_drive,product.type_Of_disk_drive)

        if product.ddc:
            self.do_select(self.ddc,product.ddc)

        if product.screen_resolution:
            self.do_select(self.screen_resolution,product.screen_resolution)

        if product.panel_type:
            self.do_select(self.panel_type,product.panel_type)

        if product.interfaces:
            self.do_click(self.interfaces,product.interfaces)






    def submit(self):
        self.do_click(self.save_button)








