from selenium.webdriver.common.by import By
from base.base_page import BasePage


class SellerDashboard:


    SELLER_DASHBOARD_AUCTION = (By.XPATH,"/html/body/div[3]/nav/ul/li[5]")
    SELLER_DASHBOARD_AUCTION_LIST = (By.XPATH,"/html/body/div[3]/nav/ul/li[5]/div/ul/li/div")
    SELLER_DASHBOARD_AUCTION_VIEW = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[3]/table/tbody/tr[2]/td[21]/a")
    SELLER_DASHBOARD_ORDERS_FILTER_BUTTON = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[3]/div/button")
    APPLY_FILTERS = (By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]")
    CLOSE = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[4]/div[2]/ul/li/button")
