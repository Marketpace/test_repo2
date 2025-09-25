from selenium.webdriver.common.by import By


class ShippingPageLocators:
    ADD_TO_CART = (By.CSS_SELECTOR, "#product-addtocart-button")
    QTY = (By.XPATH, "#qty")

    FIRST_NAME = (By.NAME, 'firstname')
    MIDDLE_NAME = (By.NAME, "middlename")
    LAST_NAME = (By.NAME, "lastname")
    PHONE_NUMBER = (By.NAME, "telephone")
    STREET = (By.NAME, "street[0]")
    CITY = (By.NAME, "city")
    ZIP = (By.NAME, "postcode")
    PIN_BG = (By.NAME, "vat_id")

    DELIVERY_TO_THE_POST_OFFICE = (
        By.CSS_SELECTOR, "#checkout-shipping-method-load > table > tbody > tr:nth-child(1) > td:nth-child(1) > input")
    DELIVERY_TO_CLIENT_ADDRESS = (
        By.CSS_SELECTOR, "#checkout-shipping-method-load > table > tbody > tr:nth-child(3) > td:nth-child(1) > input")
    # для Польщі чайлд - 3
    FROM_THE_OFFICE = (
        By.CSS_SELECTOR, "input[type='radio'][value='ss_selfpickup_ss_selfpickup']")
    NEXT = (By.CSS_SELECTOR, "#shipping-method-buttons-container > div > a > span")
    RECEPIENT_DETAILS_NEXT = (
        By.CSS_SELECTOR,
        "#recipient-modal > div > div > div.control-panel > button.button.action.continue.primary > span")
    EDIT = (By.CSS_SELECTOR,
            "#recipient-modal > div > div > div.control-panel > button.button.close > span")
