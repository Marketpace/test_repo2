from selenium.webdriver.common.by import By


class FooterLocators:


    CONTACT_US = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(1) > img")
    FEEDBACK = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(2) > img")
    SUPPORT = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(3) > img")
    FAQ = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(1) > a:nth-child(4) > img")
    PRIVACY_POLICY = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(2) > a")
    TERMS_AND_CONDITIONS = (By.CSS_SELECTOR, "#html-body > div.page-wrapper > footer > div > div > p:nth-child(3) > a")
