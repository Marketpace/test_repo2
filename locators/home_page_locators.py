from selenium.webdriver.common.by import By


class HomePageLocators:
    def __init__(self, driver, url):
        super().__init__(driver, url)

        self.LOGO = (
            By.CSS_SELECTOR, "#html-body > div.page-wrapper > header > div.header.content > a > img")

    # різні DIV на країнах
    SELLER_DASHBOARD_LINK = (By.XPATH, "//a[text()='Seller Dashboard']")
    ARROW = (By.CLASS_NAME, "customer-welcome")
    MYACCOUNT = (By.CSS_SELECTOR,
                 "#html-body > div.page-wrapper > header > div.panel.wrapper > div > ul > li.customer-welcome.active > div > ul > li:nth-child(1)")
    SIGN_OUT = (By.CSS_SELECTOR,
                "# html-body > div.page-wrapper > header > div.panel.wrapper > div > ul > li.customer-welcome.active > div > ul > li.link.authorization-link > a")
    # MY_ORDERS = (By.CSS_SELECTOR, "#block-collapsible-nav > ul > li:nth-child(2) > a")

    SEARCH = (By.XPATH, '//*[@id="search"]')
    MINICART = (By.CSS_SELECTOR,
                "#html-body > div.page-wrapper > header > div.header.content > div.minicart-wrapper")

    FASHION_AND_STYLE = (
        By.CSS_SELECTOR, "#ui-id-1 > li.level0.nav-1.category-item.first.level-top.parent.ui-menu-item")
    CHARITY_STORE = (By.CSS_SELECTOR, "#ui-id-7")
    FURNITURE = (By.CSS_SELECTOR, "#ui-id-8")
    ELECTRONICS = (By.CSS_SELECTOR, "#ui-id-10")
    OFFICE_SUPPLIERS = (By.CSS_SELECTOR, "#ui-id-18")

    VIDGET_CHARITY = (
        By.CSS_SELECTOR,
        "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(1) > a")
    VIDGET_OFFICE_STORE = (
        By.CSS_SELECTOR,
        "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(2) > a")
    VIDGET_EQUIPMENT_STORE = (
        By.CSS_SELECTOR,
        "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(3) > a")
    VIDGET_COMPANY_DAYS_TORE = (
        By.CSS_SELECTOR,
        "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(4) > a")
    VIDGET_TECHSVIT_STORE = (
        By.CSS_SELECTOR,
        "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(5) > a")

    LAPTOPS = (By.CSS_SELECTOR,
               "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(1)")
    DESKTOPS = (By.CSS_SELECTOR,
                "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(2)")
    MONITORS = (By.CSS_SELECTOR,
                "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(3)")
    CHAIRS = (By.CSS_SELECTOR,
              "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(4)")
    SWITCHES = (By.CSS_SELECTOR,
                "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(5)")

    RECENTLY_ADDED_FIRST = (
        By.CSS_SELECTOR, "#widget-slider > div > div > li:nth-child(14)")
    RECENTLY_ADDED_SECOND = (
        By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[14]")
    RECENTLY_ADDED_THIRD = (
        By.XPATH, "//html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[10]")
    RECENTLY_ADDED_FORTH = (
        By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[14]")
    RECENTLY_ADDED_FIFTH = (
        By.CSS_SELECTOR, "#widget-slider > div > div > li:nth-child(18)")
    RECENTLY_ADDED_PL = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div[2]/div[1]/div[2]/ul/div/div/li[9]")
    RECENTLY_ADDED_BG = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div[2]/div[1]/div[2]/ul/li[3]")
    RECENTLY_ADDED_RO = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div[2]/div[1]/div[2]/ul/li")

    EMAIL = (By.CSS_SELECTOR, "#email")
    PASSWORD_EX = (
        By.XPATH, "/html/body/div[3]/main/div/div/div[2]/div/div[2]/form/fieldset/div[2]/div/input")
    SIGN_IN = (By.CSS_SELECTOR, '#login-form > fieldset > div.actions-toolbar')

    Button = [
        By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button",
        By.XPATH, '//*[@id="product-addtocart-button"]',
        By.CSS_SELECTOR, "#product-addtocart-button",
        By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button/span"]
