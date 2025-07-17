import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.auction_page import AssertsAuction
from locators.auction_page_locators import AuctionPageLocators
from Utils.Composite_Page_Element import ProductForm
from Utils.builder import ProductBuilder
from locators.magento_admin_product_locators import MagentoAdminProductLocators




@pytest.mark.product
def test_create_product(driver):
    product = (
        ProductBuilder()
        .with_name("Laptop1")
        .with_price(49.99)
        .analytic_name("Laptop1_Analytic")
        .with_sku("")
        .with_visibility("3")
        .with_category("Electronics", "Laptops")
        .with_legal_entity("2")
        .with_location("30")
        .with_attribute_set("Laptops")
        .with_brand("5536")
        .with_model("TEST")
        .with_processor("ARM")
        .with_ram("5619")
        .with_type_Of_disk_drive("5608")
        .with_ddc("5557")
        .with_screen_resolution("5580")
        .build()

    )


    form = ProductForm(driver,"https://store-stage2.softserveinc.com/magento_admin/")
    form.open()
    form.do_click(MagentoAdminProductLocators.CATALOG)
    form.do_click(MagentoAdminProductLocators.PRODUCTS)
    form.do_click(MagentoAdminProductLocators.ADD)
    form.fill_form(product)
    time.sleep(7)
