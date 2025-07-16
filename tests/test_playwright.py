from playwright.sync_api import sync_playwright


def test_google_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)      # треба вказувати що False
        page = browser.new_page()

        page.goto("https://store-stage2.softserveinc.com/en_UA/customer/external/login")
        page.locator("#email").fill("6737@ukr.net")
        page.locator("xpath=/html/body/div[3]/main/div/div/div[2]/div/div[2]/form/fieldset/div[2]/div/input").fill("Password1")
        page.locator('#login-form > fieldset > div.actions-toolbar').click()


        page.locator("xpath=/html/body/div[3]/main/div[2]/div/div[3]/div[3]/div[2]/ul/div/div/li[11]").click()     # якщо не селектор треба дописувати xpath=
        page.locator('xpath=//*[@id="bidding_amount"]').fill("123")


