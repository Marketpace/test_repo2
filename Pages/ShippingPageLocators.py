from selenium.webdriver.common.by import By
from Base.BasePage import BasePage


class ShippingPageLocators(BasePage):
    AddToCart = (By.CSS_SELECTOR, "#product-addtocart-button")
    Qty = (By.XPATH, "#qty")

    FirstName = (By.NAME, 'firstname')
    MiddleName = (By.NAME, "middlename")
    LastName = (By.NAME, "lastname")
    PhoneNumber = (By.NAME, "telephone")
    Street = (By.NAME, "street[0]")
    City = (By.NAME, "city")
    ZIP = (By.NAME, "postcode")


    DeliveryToThePostOffice = (By.CSS_SELECTOR, "#checkout-shipping-method-load > table > tbody > tr:nth-child(1) > td:nth-child(1) > input")
    DeliveryToClientAddress = (By.CSS_SELECTOR, "#checkout-shipping-method-load > table > tbody > tr:nth-child(3) > td:nth-child(1) > input")
    FromtheOffice = (By.CSS_SELECTOR, "#checkout-shipping-method-load > table > tbody > tr:nth-child(3) > td:nth-child(1)")

    Next = (By.CSS_SELECTOR, "#shipping-method-buttons-container > div > a > span")
    RecepientDetailsNext = (By.CSS_SELECTOR, "#recipient-modal > div > div > div.control-panel > button.button.action.continue.primary > span")


