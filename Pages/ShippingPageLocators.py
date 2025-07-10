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
    FromtheOffice = (By.CSS_SELECTOR, "#checkout-shipping-method-load > table > tbody > tr:nth-child(5) > td:nth-child(1)")    #для Польщі чайлд - 3
    Next = (By.CSS_SELECTOR, "#shipping-method-buttons-container > div > a > span")
    RecepientDetailsNext = (By.CSS_SELECTOR, "#recipient-modal > div > div > div.control-panel > button.button.action.continue.primary > span")
    Edit = (By.CSS_SELECTOR,"#recipient-modal > div > div > div.control-panel > button.button.close > span")



    def get_all_validation_messages(self):
        messages = self.driver.find_elements(By.CSS_SELECTOR, ".field-error")  # шукаємо всі повідомлення з помилками
        visible_messages = []

        for msg in messages:
            text = msg.text.strip()
            if text:
                visible_messages.append(text)

        for i in range(len(visible_messages)):
            print(f"⚠️ Повідомлення {i + 1}: {visible_messages[i]}")

        return visible_messages

