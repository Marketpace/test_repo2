from selenium.webdriver.common.by import By
from Base.BasePage import BasePage
from Pages.HomePageLocators import HomePageLocators
from Pages.AuctionPageLocators import AuctionPageLocators
from selenium.common.exceptions import NoSuchElementException
from Pages.PaymentPageLocators import PaymentPageLocators
from Pages.ProductPageLocators import ProductPageLocators
from Pages.ShippingPageLocators import ShippingPageLocators
import time


class AssertOrderStatus(BasePage):
    # Локатори
    MY_ACCOUNT_ORDER_STATUS = (By.XPATH, "/html/body/div[3]/main/div[2]/div[1]/div[3]/table/tbody/tr[1]/td[4]")
    MY_ACCOUNT_ORDER_STATUS2 = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button")
    MY_ACCOUNT_ORDER_STATUS3 = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button")

    SELLER_DASHBOARD_LINK = (By.XPATH, "//*[text()='Seller Dashboard']")
#   SELLER_DASHBOARD_LINK = (By.XPATH,""/html/body/div[3]/header/div[1]/div/ul/li[3]/a"")

    SELLER_DASHBOARD_ORDER_STATUS = (By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[3]/table/tbody/tr[1]/td[11]/div")
    MY_ORDERS = (By.CSS_SELECTOR, "#block-collapsible-nav > ul > li:nth-child(2) > a")

    NEXT_PER_PAGE = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[2]/button[2]")
    PREVIOUS_PER_PAGE = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[2]/button[1]")


    def pending_assert(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Pending")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def mono_paid_assert(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Paid")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def mono_failed_assert(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Failed")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def pending_assert_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Pending")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус селлер дашборді")

    def mono_paid_assert_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Paid")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус селлер дашборді")

    def mono_failed_assert_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Mono Pay Failed")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус в селлер дашборді")

    def nova_poshta_shipped(self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("NP Shipped")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус")

    def nova_poshta_shipped_seller(self):
        status_element = self.driver.find_element(*self.SELLER_DASHBOARD_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("NP Shipped")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text, "статус в селлер дашборді")



    def test_steps_by_payment(self):
        self.do_click(HomePageLocators.RecentlyAdded2)
        #   payment.payment_name()
        self.do_click(ProductPageLocators.AddToCart)
        time.sleep(3)
        self.do_click(ProductPageLocators.MiniCart)
        self.do_click(ProductPageLocators.ProceedToCheckout)

        self.do_send_keys(ShippingPageLocators.FirstName, "Петро")
        self.do_send_keys(ShippingPageLocators.MiddleName, "Миколайович")
        self.do_send_keys(ShippingPageLocators.LastName, "Шевченко")
        self.do_send_keys(ShippingPageLocators.PhoneNumber, "0931122111")
        self.do_click(ShippingPageLocators.FromtheOffice)
        self.do_click(ShippingPageLocators.Next)
        self.do_click(ShippingPageLocators.RecepientDetailsNext)
        time.sleep(7)
        self.do_click(PaymentPageLocators.CheckboxMonopay)




    def pending_assert2(self):
        locators = [
            self.MY_ACCOUNT_ORDER_STATUS,
            self.MY_ACCOUNT_ORDER_STATUS2,
            self.MY_ACCOUNT_ORDER_STATUS3
        ]
        for locator in locators:
            try:
                # Знаходимо елемент за локатором
                status_element = self.driver.find_element(*locator)
                status_text = status_element.text.strip()

                # Якщо знайдений статус 'Pending'
                if status_text == "Processing":
                    print(f"Статус знайдений: {status_text}")
                    return  # Тест проходить, якщо знайдено статус

            except NoSuchElementException:
                continue  # Якщо елемент не знайдено, пробуємо наступний локатор
        assert False, "Статус 'Pending' не знайдено на жодному з локаторів.             "  # Якщо статус не знайдений на жодному з локаторів




    def get_all_validation_messages(self):
        messages = self.driver.find_elements(By.CSS_SELECTOR, ".field-error")  # локатор — підлаштуй!
        visible_messages = []

        for msg in messages:
            text = msg.text.strip()
            if text:
                visible_messages.append(text)

        for i, msg in enumerate(visible_messages, start=1):
            print(f"⚠️ Повідомлення {i}: {msg}")

        return visible_messages
