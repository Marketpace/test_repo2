from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage


def test_Welco(driver):

    Welc = BasePage(driver, "https://store-stage2.softserveinc.com/")
    Welc.open()
    time.sleep(5)
    Welcomes = driver.find_element(
        By.XPATH, "/html/body/div[3]/header/div[1]/div/ul/li[1]/span")
    driver.execute_script(
        "arguments[0].style.border='3px solid yellow'", Welcomes)
    assert Welcomes.is_displayed()
    print(Welcomes.text)
    time.sleep(5)
