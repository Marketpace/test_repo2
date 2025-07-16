from selenium.webdriver.common.by import By
from base.base_page import BasePage


class ProductPageLocators:

    AddToCart = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button")
    Qty = (By.XPATH, "#qty")

    MiniCart = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > header > div.header.content > div.minicart-wrapper > a > span.counter.qty > span.counter-number")

    ProceedToCheckout = (By.CSS_SELECTOR, "#minicart-content-wrapper > div.block-content > div:nth-child(4)")
    DeleteFromCart = (By.CSS_SELECTOR, "#mini-cart > li > div > div > div.product.actions > div.secondary > a")
    ViewAndEditCart = (By.CSS_SELECTOR, "# #minicart-content-wrapper > div.block-content > div:nth-child(7) > div > a > span")
    LoadingWheel = (By.XPATH, '//*[@id="html-body"]/div[3]/header/div[2]/div[1]/a/span[2]/div/div/img')
    LoadingWheel2 = (By.XPATH, "/html/body/div[3]/header/div[2]/div[1]/a/span[2]/div")

