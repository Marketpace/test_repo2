from selenium.webdriver.common.by import By
from Base.BasePage import BasePage
from Pages.HomePageLocators import HomePageLocators
from Pages.AuctionPageLocators import AuctionPageLocators




class AssertsAuction(BasePage):


    # Локатори
    MIN_BID_LOCATOR = (By.XPATH,"/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[3]/span")  # показується як ₴ 184.00
    CURRENT_BID = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[2]/span")
    BID_INPUT_LOCATOR = (By.CSS_SELECTOR, '#bidding_amount')  # Поле введення ставки
    SUBMIT_BID_LOCATOR = (By.CSS_SELECTOR, "#submit_bid")  # Кнопка підтвердження


    def __init__(self, driver, url):
        super().__init__(driver,url)  # Ініціалізація базового класу
        self.page1 = AuctionPageLocators(driver, url)

    def assert_auctions (self):

        next_bid_element = self.driver.find_element(*self.page1.NextMinimumBid)
        next_bid_text = next_bid_element.text.strip()                                                                # Отримуємо текст і видаляємо зайві пробіли
        expected_bid = self.get_min_bid_one()                                                                        # Отримуємо мінімальну ставку
        assert expected_bid in next_bid_text, f"Текст '{next_bid_text}' не відповідає "
        print(next_bid_text,"Некст бід відповідає")

        current_bid_element = self.driver.find_element(*self.page1.CurrentBid)
        current_bid_text = current_bid_element.text.strip()
        expected_bid2 = self.value_for_current_assert()
        assert expected_bid2 in current_bid_text, f"Текст '{current_bid_text}' не відповідає "
        print(current_bid_text,"Каррент бід відповідає")


    def value_for_current_assert(self):
        cyr_bid_element = self.driver.find_element(*self.CURRENT_BID)
        cyr_bid_text = cyr_bid_element.text
        cyr_bid = str(cyr_bid_text.replace("₴", "").split(".")[0].strip())
        return f"₴ {cyr_bid}"


    def get_min_bid_one(self):
        min_bid_element = self.driver.find_element(*self.MIN_BID_LOCATOR)  # з зірочкою можна любий   By.CSS_SELECTOR - By.XPATH - By.NAME
        min_bid_text = min_bid_element.text
        min_bid = str(min_bid_text.replace("₴", "").split(".")[0].strip())  # форматуємо з -  ₴ 184.00  у  184
        bid_input = self.driver.find_element(*self.BID_INPUT_LOCATOR)     # Вводимо мінімальну ставку в поле
        bid_input.send_keys(min_bid)
        return f"₴ {min_bid}"                                             # повертає значення для методу з ассертами






#        Current_Bid = self.driver.find_element(*self.page1.NextMinimumBid)
#        assert "₴ 576" in Current_Bid.text, f"Текст '{Current_Bid.text}' не відповідає"
#        print("Карент бід відповідає")

#       Current_Amount = self.driver.find_element(*self.page1.NextMinimumBid)
#       assert "576" in Current_Amount.text, f"Текст '{Current_Amount.text}' не відповідає"
#       print("Карент Амоунт бід відповідає")

#       Bid_Amount = self.driver.find_element(*self.page1.NextMinimumBid)
#       assert "576" in Bid_Amount.text, f"Текст '{Bid_Amount.text}' не відповідає"
#      print("Бід Амоунт бід відповідає")

