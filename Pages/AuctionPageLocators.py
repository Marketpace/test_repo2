import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Base.BasePage import BasePage



class AuctionPageLocators(BasePage):

#    PlaceBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/form/div/button/span")
    EnterBid = (By.XPATH, "#bidding_amount")
    AutoBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/form/div/div/input")
    BuyNow = (By.CSS_SELECTOR, "# product-buynow-button")
    Confirm = (By.XPATH, "/html/body/div[5]/aside[1]/div[2]/footer/button[1]")
    PlaceBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/form/div/button/span")


    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.InitialBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[1]/span")
        self.CurrentBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[2]/span")
        self.NextMinimumBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[3]/span")
        self.SuccessBidMsg = (By.CSS_SELECTOR, "#maincontent > div.page.messages")
#        self.PlaceBid = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/form/div/button/span")



    def get_table_cell_text(driver, row_num, col_num):
        table_locator = (By.XPATH, '//*[@id="container"]/div/div[3]')
        table_selector = table_locator[1]
        cell_locator = (By.XPATH, f"{table_selector}/table/tbody/tr[{row_num}]/td[{col_num}]/div")
        return cell_locator






