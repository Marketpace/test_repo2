from selenium.webdriver.common.by import By


class MagentoAdmin:
    STORES_ADMIN = (By.XPATH, "/html/body/div[2]/nav/ul/li[14]/a")
    EMAIL_LOG_ADMIN = (
        By.XPATH, "/html/body/div[2]/nav/ul/li[14]/div/ul/li[2]/ul/li[3]/div/ul/li[1]/a")
    SELECT = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[10]/div")
    VIEW = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[10]/div/ul/li[1]")
    PRODUCT_NOTIFICATION = (By.XPATH, "/html/body/div[4]/aside[4]")
    PRICE_NOTIFICATION = (By.XPATH, "//td[contains(text(), '₴ 100.00')]")
    CLOSE = (By.XPATH, "/html/body/div[4]/aside[2]/div[2]/header/button")

    SALES = (By.CSS_SELECTOR, "#menu-magento-sales-sales")
    ORDERS = (By.CSS_SELECTOR,
              "#menu-magento-sales-sales > div > ul > li.item-sales-operation.parent.level-1 > div > ul > li.item-sales-order.level-2")
    VIEW_ORDER = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[20]")
    INVOICE_TAB = (
        By.XPATH, "/html/body/div[2]/main/div[1]/div[2]/div/div/button[7]")
    INVOICE_NUMBER = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/form/section[1]/div[2]/div/table/tbody/tr[1]/td/input")
    INVOICE_DATE = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/form/section[1]/div[2]/div/table/tbody/tr[2]/td/button")
    GO_TODAY = (By.XPATH, "/html/body/div[3]/div[2]/button[1]")
    CLOSE = (By.XPATH, "/html/body/div[3]/div[2]/button[2]")
    SALE_DATE = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/form/section[1]/div[2]/div/table/tbody/tr[3]/td/button")
    SUBMIT_INVOICE = (
        By.XPATH,
        "/html/body/div[2]/main/div[2]/div/div/form/section[5]/section[2]/div[2]/div[2]/div[2]/div[3]/button[1]")
