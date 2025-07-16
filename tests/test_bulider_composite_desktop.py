import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.auction_page import AssertsAuction
from locators.auction_page_locators import AuctionPageLocators
from Utils.Composite_Page_Element import ProductForm
from Utils.builder import ProductBuilder
from locators.Admin import Admin





def test_create_product(driver):
    product = (
        ProductBuilder()
        .with_name("Smart Watch")
        .with_price(49.99)
        .analytic_name("привыт")
        .with_sku("")
        .with_visibility("3")
        .with_attribute_set("Desktops")
        .build()

    )


    form = ProductForm(driver,"https://store-stage2.softserveinc.com/magento_admin/")
    form.open()
    form.do_click(Admin.Catalog)
    time.sleep(2)
    form.do_click(Admin.Products)
    time.sleep(2)
    form.do_click(Admin.Add)
    time.sleep(2)
    form.fill_form(product)
    time.sleep(5)
