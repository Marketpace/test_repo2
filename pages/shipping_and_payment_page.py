from selenium.webdriver.common.by import By
from base.base_page import BasePage



class ShippingAndPaymentPage(BasePage):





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








