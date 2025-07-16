from selenium.webdriver.common.by import By
from base.base_page import BasePage
from selenium import webdriver

class MyAccountPage(BasePage):

    PRICE = (By.XPATH,"/html/body/div[3]/main/div[2]/div[1]/div[3]/table/tbody/tr[2]/td[2]")
    STATUS = (By.XPATH, "/html/body/div[3]/main/div[2]/div[1]/div[3]/table/tbody/tr[2]/td[3]")
    SEARCH = (By.CSS_SELECTOR,"#ui-id-2")
    LAPTOP = (By.CSS_SELECTOR,"#ui-id-3 > span")
    SSOLogin = (By.CSS_SELECTOR, "#sso-post-login-link")
    Sales = (By.CSS_SELECTOR, '#menu-magento-sales-sales > a > span')
    Invoices = (By.CSS_SELECTOR,'#menu-magento-sales-sales > div > ul > li.item-sales-operation.parent.level-1 > div > ul > li.item-sales-invoice.level-2 > a > span')
    Pay_Order = (By.XPATH, "/ html / body / div[3] / main / div[2] / div[1] / div[1] / div[2] / div[2] / div / button")