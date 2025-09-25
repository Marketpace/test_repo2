from selenium.webdriver.common.by import By


class SellerDashboard:
    SELLER_DASHBOARD_AUCTION = (By.XPATH, "/html/body/div[3]/nav/ul/li[5]")
    SELLER_DASHBOARD_AUCTION_LIST = (
        By.XPATH, "/html/body/div[3]/nav/ul/li[5]/div/ul/li/div")
    SELLER_DASHBOARD_AUCTION_VIEW = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[3]/table/tbody/tr[2]/td[21]/a")
    SELLER_DASHBOARD_ORDERS_FILTER_BUTTON = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[3]/div/button")
    APPLY_FILTERS = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]")
    CLOSE = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[4]/div[2]/ul/li/button")

    SWITCH_PANEL = (By.CSS_SELECTOR, "#switcher-store > div")
    SWITCH_PANEL_RO = (
        By.CSS_SELECTOR, "#switcher-store > div > ul > li:nth-child(4)")

    EDIT_ORDER = (By.CSS_SELECTOR,
                  "#wk-mp-maincontent > div.wk-mp-columns > div > div > div.admin__data-grid-wrap > table > tbody > tr:nth-child(1) > td.data-grid-actions-cell > a")
    CREATE_XML = (
        By.XPATH, "/html/body/div[3]/main/div[2]/div/div[1]/div/div[2]/div/a[6]/button")

    PRODUCTS = (By.XPATH, "/html/body/div[3]/nav/ul/li[3]/a")
    MY_PRODUCT_LIST = (
        By.XPATH, "/html/body/div[3]/nav/ul/li[3]/div/ul/li/div/ul/li[1]/a")
    VISIBILITY_PRODUCT_GRID = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div[3]/div[3]/table/tbody/tr[2]/td[19]/div")

    SELLER_DASHBOARD_ORDER_STATUS = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[3]/table/tbody/tr[1]/td[11]/div")
    MY_ORDERS = (By.CSS_SELECTOR,
                 "#block-collapsible-nav > ul > li:nth-child(2) > a")

    NEXT_PER_PAGE = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[2]/button[2]")
    PREVIOUS_PER_PAGE = (
        By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[2]/div[2]/div/div[2]/div/div[2]/button[1]")
