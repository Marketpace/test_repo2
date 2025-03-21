from selenium import webdriver
import pytest
import time
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

@pytest.fixture()
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")  # Відкривати браузер у повноекранному режимі
    chrome_options.add_argument("--force-device-scale-factor=1")  # Встановлює масштаб у 100%
    chrome_options.add_argument("--high-dpi-support=1")  # Для коректного рендерингу


    driver = webdriver.Chrome(options=chrome_options)
#   driver.get("https://store-stage2.softserveinc.com")    не треба , бо є в BasePage

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    time.sleep(4)
    yield driver
    driver.quit()