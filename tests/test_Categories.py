from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage



def test_Categories(driver):

    category = BasePage(driver,"https://store-stage2.softserveinc.com/")
    category.open()

    widgets = driver.find_elements(By.CSS_SELECTOR, ".category-item.col-xs-1.col-s-2.col-mm-3.col-m-4.col-l-7")

    for i, widget in enumerate(widgets):
        if widget.is_displayed():
            print(f"✅ Віджет {i+1} — видимий:{widget.text}")
        else:
            print(f"❌ Віджет {i+1} — НЕ видимий (можливо прихований)")



