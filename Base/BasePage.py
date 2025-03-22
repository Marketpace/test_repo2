from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

        def __init__(self, driver, url, implicit_wait=5):
                self.driver = driver
                self.url = url
                self.driver.implicitly_wait(implicit_wait)

        def open(self):
                self.driver.get(self.url)

#        def do_click(self, locator, timeout=5):
#                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator)).click()

        def do_click(self, locator, timeout=10, implicit_wait=5):
                self.driver.implicitly_wait(implicit_wait)                                                      # Встановлюємо неявне очікування тільки для цього методу
                WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator)).click()          # Явне очікування, поки елемент не стане клікабельним




        def do_send_keys(self, locator, value, timeout=5):
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((locator))).send_keys(value)

        def wait(self, locator, timeout=5):
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((locator)))




       # def open(self, driver):
                #self.driver.get(self.url)




