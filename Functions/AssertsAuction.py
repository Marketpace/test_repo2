from selenium.webdriver.common.by import By
from Base.BasePage import BasePage
from Pages.HomePageLocators import HomePageLocators
from Pages.AuctionPageLocators import AuctionPageLocators




class AssertsAuction(BasePage):


    # Локатори
    MIN_BID_LOCATOR = (By.XPATH,"/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[3]/span")  # показується як ₴ 184.00
    BID_INPUT_LOCATOR = (By.CSS_SELECTOR, '#bidding_amount')  # Поле введення ставки
    SUBMIT_BID_LOCATOR = (By.CSS_SELECTOR, "#submit_bid")  # Кнопка підтвердження


    def __init__(self, driver, url):
        super().__init__(driver,url)  # Ініціалізація базового класу
        self.page1 = AuctionPageLocators(driver, url)

    def assert_auctions (self):

        Current_Bid = self.driver.find_element(*self.page1.CurrentBid)
        assert "₴ 156" in Current_Bid.text, f"Текст '{Current_Bid.text}' не відповідає"
        print("Карент бід відповідає")

        Current_Amount = self.driver.find_element(*self.page1.CurrentBid)
        assert "156" in Current_Amount.text, f"Текст '{Current_Amount.text}' не відповідає"
        print("Карент Амоунт бід відповідає")

        Bid_Amount = self.driver.find_element(*self.page1.CurrentBid)
        assert "156" in Bid_Amount.text, f"Текст '{Bid_Amount.text}' не відповідає"
        print("Бід Амоунт бід відповідає")



    def get_min_bid_one(self):
        min_bid_element = self.driver.find_element(*self.MIN_BID_LOCATOR)  # з зірочкою можна любий   By.CSS_SELECTOR - By.XPATH - By.NAME
        min_bid_text = min_bid_element.text
        min_bid = str(min_bid_text.replace("₴", "").split(".")[0].strip())  # форматуємо з -  ₴ 184.00  у  184
        bid_input = self.driver.find_element(*self.BID_INPUT_LOCATOR)     # Вводимо мінімальну ставку в поле
        bid_input.send_keys(min_bid)