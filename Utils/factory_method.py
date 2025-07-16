
from Utils.Composite_Page_Element import ProductForm
from pages.auction_page import AuctionPageLocators




class PageFactory:
    @staticmethod
    def get_page(page_name, driver):
        base_url = "https://store-stage2.softserveinc.com/magento_admin/"

        if page_name == "product_form":
            return ProductForm(driver, base_url)
        elif page_name == "login":
            return AuctionPageLocators(driver, base_url)
        else:
            raise ValueError(f"Unknown page: {page_name}")






