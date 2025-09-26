from selenium.webdriver.common.by import By
from base.base_page import BasePage


class BankPageLocators(BasePage):
    M0N0_CART_NUMBER = (By.CSS_SELECTOR, '#cardNumber')
    MONO_DATE = (By.CSS_SELECTOR, '#expiresAt')
    MONO_CVV = (By.CSS_SELECTOR, '#cvc')
    MONO_SUBMIT = (By.CSS_SELECTOR, '#payWithCardButton > span > span > div')
    MONO_OK = (By.CSS_SELECTOR,
               '#main > div > div > div.main-layout--card--wrapper > div > div.card-content.card-content--footer.main-layout--form > div > button.main-layout--button.m-button-primary')
    #    Continue =(By.CSS_SELECTOR, "#main > div > div > div.main-layout--card--wrapper
    #    > div > div.card-content.card-content--footer.main-layout--form > div")
    MONO_CONTINUE = (By.ID, "back_to_store_btn")
    MONO_CANCEL = (By.CSS_SELECTOR, 'button[data-button-action="tds_failed"]')
    # back_to_store_btn

    STRIPE_CARD = (
        By.CSS_SELECTOR, "#payment-form > div > div > div > div.PaymentMethodForm > div.Accordion > div:nth-child(1)")
    STRIPE_BLIK = (
        By.CSS_SELECTOR, "#payment-form > div > div > div > div.PaymentMethodForm > div.Accordion > div:nth-child(2)")
    STRIPE_CART_NUMBER = (By.CSS_SELECTOR, "#cardNumber")
    STRIPE_DATE = (By.CSS_SELECTOR, "#cardExpiry")
    STRIPE_CVV = (By.CSS_SELECTOR, "#cardCvc")
    STRIPE_CARDHOLDER_NAME = (By.CSS_SELECTOR, "#billingName")
    STRIPE_SUBMIT = (
        By.CSS_SELECTOR,
        "#payment-form > div > div > div > div.PaymentForm-confirmPaymentContainer.mt5.flex-item.width-grow > div")

    WAYFORPAY_CART_NUMBER = (By.ID, "cardpay-cardnumber")
    WAYFORPAY_DATE = (By.ID, "cardpay-validity")
    WAYFORPAY_CVV = (By.ID, "cardpay-cardsecure")
    WAYFORPAY_SUBMIT = (
        By.CSS_SELECTOR, "#cardpay > div.form-actions.text-center > div")
