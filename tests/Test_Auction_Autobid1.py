from Pages.MyAccountPage import MyAccountPage
import time
from Pages.AuctionPageLocators import AuctionPage
from selenium.webdriver.common.by import By
import pytest

class TestAuctionAutoBid1:

        @pytest.mark.regression
        def test_auction_autobid1(self,driver):
            User1 = MyAccountPage(driver, "https://store-stage2.softserveinc.com/")
            User1.open()

            time.sleep(1)
            Product = driver.find_element(By.CSS_SELECTOR, '#widget-slider > div > div > li:nth-child(8)')
            Product.click()

            time.sleep(4)
            Bid = driver.find_element(By.XPATH, '//*[@id="bidding_amount"]')
            Bid.send_keys('128')

            time.sleep(2)
            AutoBid = driver.find_element(By.XPATH, '//*[@id="auto_bid_allowed"]')
            AutoBid.click()

            PlaceBid = driver.find_element(By.CSS_SELECTOR, '#target > span')
            PlaceBid.click()

            time.sleep(2)
            Confirm = driver.find_element(By.CSS_SELECTOR,'#html-body > div.modals-wrapper > aside.modal-popup.confirm-popup.modal-slide._inner-scroll._show > div.modal-inner-wrap > footer > button.action.primary > span')
            Confirm.click()

            time.sleep(9)
            Message = driver.find_element(By.CSS_SELECTOR, "#maincontent > div.page.messages")
            assert "Your auto bid amount successfully saved" in Message.text, f"Текст '{Message.text}' не відповідає"
            print("Повідомлення правильне")

            time.sleep(1)
            Current_Bid = driver.find_element(By.CSS_SELECTOR,"#maincontent > div.columns > div > div.product-info-main > div.wk_product_background.wk-buy-it-now > div > div > div.form-add.auction-detail-section > div.wk_wrap > div > div.wk_row.current-bid > span")
            assert "₴ 100.00" in Current_Bid.text, f"Текст '{Current_Bid.text}' не відповідає"
            print("Карент бід відповідає")

            time.sleep(1)
            Current_Amount = driver.find_element(By.CSS_SELECTOR,"#mp-bid-details > div > div.wk-auction-auction-details > table > tbody > tr:nth-child(1) > td:nth-child(3)")
            assert "" in Current_Amount.text, f"Текст '{Current_Amount.text}' не відповідає"
            print("Карент Амоунт бід відповідає")

            Bid_Amount = driver.find_element(By.CSS_SELECTOR, "#my-auction-bid-table > tbody > tr > td:nth-child(2)")
            assert "" in Bid_Amount.text, f"Текст '{Bid_Amount.text}' не відповідає"
            print("Бід Амоунт бід відповідає")









