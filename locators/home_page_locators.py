from selenium.webdriver.common.by import By
from base.base_page import BasePage


class HomePageLocators:
    def __init__(self, driver):
        super().__init__(driver)

        self.Logo = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > header > div.header.content > a > img")
    SellerDashboard = (By.XPATH, "#html-body > div.page-wrapper > header > div.panel.wrapper > div > ul > li:nth-child(3) > a")

    Arrow = (By.CLASS_NAME, "customer-name")
    MyAccount = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > header > div.panel.wrapper > div > ul > li.customer-welcome.active > div > ul > li:nth-child(1)")
    SignOut = (By.CSS_SELECTOR, "# html-body > div.page-wrapper > header > div.panel.wrapper > div > ul > li.customer-welcome.active > div > ul > li.link.authorization-link > a")
    MY_ORDERS = (By.CSS_SELECTOR, "#block-collapsible-nav > ul > li:nth-child(2) > a")

    Search = (By.XPATH, '//*[@id="search"]')
    MiniCart = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > header > div.header.content > div.minicart-wrapper")

    FashionAndStyle = (By.CSS_SELECTOR, "#ui-id-1 > li.level0.nav-1.category-item.first.level-top.parent.ui-menu-item")
    CharityStore = (By.CSS_SELECTOR, "#ui-id-7")
    Furniture = (By.CSS_SELECTOR, "#ui-id-8")
    Electronics = (By.CSS_SELECTOR, "#ui-id-10")
    OfficeSuppliers = (By.CSS_SELECTOR, "#ui-id-18")

    VidgetCharity = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(1) > a")
    VidgetOfficeStore = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(2) > a")
    VidgetEquipmentStore = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(3) > a")
    VidgetCompanyDayStore = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(4) > a")
    VidgetTechSvitStore = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(2) > div.ss-grid > div:nth-child(5) > a")


    Laptops = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(1)")
    Desktops = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(2)")
    Monitors = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(3)")
    Chairs = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(4)")
    Switches = (By.CSS_SELECTOR, "# maincontent > div.columns > div > div:nth-child(8) > div:nth-child(5) > div.ss-grid > div:nth-child(5)")


    RecentlyAdded1 = (By.CSS_SELECTOR, "#widget-slider > div > div > li:nth-child(14)")
    RecentlyAdded2 = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[14]")
    RecentlyAdded3 = (By.XPATH, "//html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[10]")
    RecentlyAdded4 = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[11]")
    RecentlyAdded5 = (By.CSS_SELECTOR, "#widget-slider > div > div > li:nth-child(18)")


    ContactUS = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(1) > img")
    Feedback = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(2) > img")
    Support = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(3) > img")
    FAQ = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(4) > img")

    PrivacyPolicy = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(2) > a")
    TermsAndConditions = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(3) > a")

    Email = (By.CSS_SELECTOR, "#email")
    PasswordEx = (By.XPATH, "/html/body/div[3]/main/div/div/div[2]/div/div[2]/form/fieldset/div[2]/div/input")
    SignIn = (By.CSS_SELECTOR, '#login-form > fieldset > div.actions-toolbar')


    SELLER_DASHBOARD_LINK = (By.XPATH, "/html/body/div[3]/header/div[1]/div/ul/li[3]/a")
    SELLER_DASHBOARD_AUCTION = (By.XPATH,"/html/body/div[3]/nav/ul/li[5]")
    SELLER_DASHBOARD_AUCTION_LIST = (By.XPATH,"/html/body/div[3]/nav/ul/li[5]/div/ul/li/div")
    SELLER_DASHBOARD_AUCTION_VIEW = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[3]/table/tbody/tr[2]/td[21]/a")


    SELLER_DASHBOARD_ORDERS_FILTER_BUTTON = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[3]/div/button")


    Stores_Admin = (By.XPATH, "/html/body/div[2]/nav/ul/li[14]/a")
    Email_Log_Admin =  (By.XPATH, "/html/body/div[2]/nav/ul/li[14]/div/ul/li[2]/ul/li[3]/div/ul/li[1]/a")
    Select = (By.XPATH,  "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[10]/div")
    View = (By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[1]/td[10]/div/ul/li[1]")
    Product_Notification = (By.XPATH, "/html/body/div[4]/aside[4]")
    Price_Notification = (By.XPATH,"//td[contains(text(), '₴ 100.00')]")
    Close = (By.XPATH,"/html/body/div[4]/aside[2]/div[2]/header/button")

    Button = [
        By.XPATH,"/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button",
        By.XPATH,'//*[@id="product-addtocart-button"]',
        By.CSS_SELECTOR,"#product-addtocart-button",
        By.XPATH,"/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button/span"]


