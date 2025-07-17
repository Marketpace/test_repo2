from selenium.webdriver.common.by import By
from base.base_page import BasePage




class MagentoAdmin:


    STORES_ADMIN = (By.XPATH, "/html/body/div[2]/nav/ul/li[14]/a")
    EMAIL_LOG_ADMIN = (By.XPATH, "/html/body/div[2]/nav/ul/li[14]/div/ul/li[2]/ul/li[3]/div/ul/li[1]/a")
    SELECT = (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[10]/div")
    VIEW = (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[10]/div/ul/li[1]")
    PRODUCT_NOTIFICATION = (By.XPATH, "/html/body/div[4]/aside[4]")
    PRICE_NOTIFICATION = (By.XPATH, "//td[contains(text(), '₴ 100.00')]")
    CLOSE = (By.XPATH, "/html/body/div[4]/aside[2]/div[2]/header/button")