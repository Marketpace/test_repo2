from selenium.webdriver.common.by import By
from base.base_page import BasePage


class PaymentPageLocators(BasePage):
    CHECKBOX_MONOPAY = (By.CSS_SELECTOR, "#monopay")
    CHECKBOX_BANK_TRANSER = (
        By.XPATH,
        "/html/body/div[3]/main/div[2]/div/div/div[3]/ol/li[3]/div/form/fieldset/div[2]/div/div/div[2]/div[1]/input")
    PLACE_ORDER = (By.XPATH, "//span[text()='Place Order']")
    PLACE_ORDER2 = (By.CSS_SELECTOR, "#stripe-checkout-actions-toolbar > div")
    PLACE_ORDER3 = (By.XPATH, "//button[.//span[text()='Place Order']]")
    PLACE_ORDER4 = (By.CSS_SELECTOR,
                    "#checkout-payment-method-load > div > div > div.payment-method._active > div.payment-method-content.wayforpay > div.actions-toolbar > div > button > span")
    CHECKBOX_STRIPE = (By.ID, "stripe_payments_checkout")
    CHECKBOX_WAYFORPAY = (By.ID, "wayforpay")
    SPINNER_CHECKOUT = (By.CSS_SELECTOR, "#html-body > div.loading-mask")

    PLACE_ORDER_LOOP = [
        (By.CSS_SELECTOR, "#stripe-checkout-actions-toolbar > div > button > span"),
        (By.CSS_SELECTOR, "#stripe-checkout-actions-toolbar > div"),
        (By.XPATH, "//span[text()='Place Order']")
    ]
