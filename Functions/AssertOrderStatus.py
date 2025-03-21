from selenium.webdriver.common.by import By
from Base.BasePage import BasePage
from Pages.HomePageLocators import HomePageLocators
from Pages.AuctionPageLocators import AuctionPageLocators




class AssertOrderStatus(BasePage):


    # Локатори
    MY_ACCOUNT_ORDER_STATUS = (By.XPATH,"/html/body/div[3]/main/div[2]/div[1]/div[3]/table/tbody/tr[1]/td[4]")
    MY_ORDERS = (By.CSS_SELECTOR, "#block-collapsible-nav > ul > li:nth-child(2) > a")


    def pending_assert (self):
        status_element = self.driver.find_element(*self.MY_ACCOUNT_ORDER_STATUS)
        status_text = status_element.text.strip()
        expected_status = ("Processing")
        assert expected_status == status_text, f"Текст '{status_text}' не відповідає "
        print(status_text,"статус")