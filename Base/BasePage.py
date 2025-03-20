from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

        def __init__(self, driver, url):
                self.driver = driver
                self.url = url

        def open(self):
                self.driver.get(self.url)

        def do_click(self, locator, timeout=5):
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator)).click()

        def do_send_keys(self, locator, value, timeout=5):
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((locator))).send_keys(value)

        def wait(self, locator, timeout=5):
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((locator)))




       # def open(self, driver):
                #self.driver.get(self.url)




