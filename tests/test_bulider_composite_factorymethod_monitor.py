import time
import pytest
from selenium.webdriver.common.by import By
from locators.home_page_locators import HomePageLocators
from pages.auction_page import AssertsAuction
from locators.auction_page_locators import AuctionPageLocators
from Utils.Composite_Page_Element import ProductForm
from Utils.builder import ProductBuilder
from Utils.factory_method import PageFactory
from locators.magento_admin_product_locators import MagentoAdminProductLocators





def test_create_product(driver):
    product = (
        ProductBuilder()
        .with_name("Monitor1")
        .with_price(49.99)
        .analytic_name("Monitor1_Analytic")
        .with_sku("")
        .with_visibility("3")
        .with_category("Electronics", "Monitors")
        .with_legal_entity("2")
        .with_location("30")
        .with_attribute_set("Monitor")
        .with_brand("5536")
        .with_model("TEST")
        .with_processor("ARM")
        .with_ram("5619")
        .with_type_Of_disk_drive("5608")
        .with_ddc("5557")
        .build()

    )

    form = PageFactory.get_page("product_form", driver)              # - це page factory
    form.open()
    form.do_click(MagentoAdminProductLocators.CATALOG)
    time.sleep(2)
    form.do_click(MagentoAdminProductLocators.PRODUCTS)
    time.sleep(2)
    form.do_click(MagentoAdminProductLocators.ADD)
    time.sleep(2)
    form.fill_form(product)
    time.sleep(5)
