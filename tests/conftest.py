from selenium import webdriver
import pytest
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

@pytest.fixture()
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")  # Відкривати браузер у повноекранному режимі
    chrome_options.add_argument("--force-device-scale-factor=1")  # Встановлює масштаб у 100%
    chrome_options.add_argument("--high-dpi-support=1")  # Для коректного рендерингу
#   chrome_options.add_argument("--incognito")


    driver = webdriver.Chrome(options=chrome_options)
#   driver.get("https://store-stage2.softserveinc.com")    не треба , бо є в BasePage

    driver.implicitly_wait(8)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    yield driver
    driver.quit()




@pytest.fixture()
def driver_incognito():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")  # Відкривати браузер у повноекранному режимі
    chrome_options.add_argument("--force-device-scale-factor=1")  # Встановлює масштаб у 100%
    chrome_options.add_argument("--high-dpi-support=1")  # Для коректного рендерингу
    chrome_options.add_argument("--incognito")


    driver = webdriver.Chrome(options=chrome_options)
#   driver.get("https://store-stage2.softserveinc.com")    не треба , бо є в BasePage

    driver.implicitly_wait(8)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    yield driver
    driver.quit()