from selenium.webdriver.common.by import By


class ProductPageLocators:
    ADD_TO_CART = (
        By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button")
    ADD_TO_CART_SECOND = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div[3]/div[3]/form/div/div/div[2]/button/span")
    MINI_CART = (By.CSS_SELECTOR,
                 "#html-body > div.page-wrapper > header > div.header.content > div.minicart-wrapper > a > span.counter.qty > span.counter-number")
    PROCEED_TO_CHECKOUT = (
        By.CSS_SELECTOR, "#minicart-content-wrapper > div.block-content > div:nth-child(4)")
    SPINNER_MINI_CART = (
        By.XPATH, "/html/body/div[3]/header/div[2]/div[1]/a/span[2]/div")

    QTY = (By.XPATH, "#qty")
    DELETE_FROM_CART = (
        By.CSS_SELECTOR, "#mini-cart > li > div > div > div.product.actions > div.secondary > a")
    VIEW_AND_EDIT_CART = (
        By.CSS_SELECTOR, "# #minicart-content-wrapper > div.block-content > div:nth-child(7) > div > a > span")
    LOADING_WHEEL_FIRST = (
        By.XPATH, '//*[@id="html-body"]/div[3]/header/div[2]/div[1]/a/span[2]/div/div/img')
    LOADING_WHEEL_SECOND = (
        By.XPATH, "/html/body/div[3]/header/div[2]/div[1]/a/span[2]/div")

    ADD_TO_CART_LOOP = [
        (By.XPATH,
         "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/form/div/div/div[2]/button"),
        (By.XPATH,
         "/html/body/div[2]/main/div[2]/div/div[3]/div[3]/form/div/div/div[2]/button/span"),
        (By.XPATH, "//span[text()='Add to Cart']")
    ]

    MINI_CART_LOOP = [
        (By.CSS_SELECTOR,
         "#html-body > div.page-wrapper > header > div.header.content > div.minicart-wrapper > a > span.counter.qty > span.counter-number"),
        (By.CSS_SELECTOR,
         "#html-body > div.page-wrapper > header > div.header.content > div.minicart-wrapper > a > span.counter.qty"),
        (By.CSS_SELECTOR, "/html/body/div[3]/header/div[2]/div[1]/a")
    ]
