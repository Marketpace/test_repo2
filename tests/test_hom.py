from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage
from selenium.webdriver.common.keys import Keys


def highlight(driver, element):
    driver.execute_script(
        "arguments[0].style.border='5px solid blue';", element)


def test_slider(driver):

    slider = BasePage(driver, "https://store-stage2.softserveinc.com")
    slider.open()
    time.sleep(5)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)

    current_slide = driver.find_elements(By.CLASS_NAME,
                                         "ss-grid")

    for i in current_slide:
        print(i.text)
        print(current_slide)

    time.sleep(3)
