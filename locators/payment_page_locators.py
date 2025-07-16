from selenium.webdriver.common.by import By
from base.base_page import BasePage


class PaymentPageLocators(BasePage):

    CheckboxMonopay = (By.CSS_SELECTOR, "#monopay")
    PlaceOrder = (By.CSS_SELECTOR, "#checkout-payment-method-load > div > div > div.payment-method._active > div.payment-method-content.monopay > div.actions-toolbar > div > button > span")
