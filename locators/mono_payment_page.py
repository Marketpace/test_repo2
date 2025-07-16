from selenium.webdriver.common.by import By
from base.base_page import BasePage


class MonoPaymentPage(BasePage):


    CartN = (By.CSS_SELECTOR, '#cardNumber')
    Date = (By.CSS_SELECTOR, '#expiresAt')
    CVV = (By.CSS_SELECTOR, '#cvc')
    Submit = (By.CSS_SELECTOR, '#payWithCardButton > span > span > div')
    Ok = (By.CSS_SELECTOR, '#main > div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div > button.main-layout--button.m-button-primary')
    Continue =(By.CSS_SELECTOR, "#main > div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div")
#back_to_store_btn