from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException



class BasePage:

        def __init__(self, driver, url, implicit_wait=5):
                print("батьківський конструктор")
                self.driver = driver
                self.url = url
                self.driver.implicitly_wait(implicit_wait)


        def open(self):
                self.driver.get(self.url)

        def find(self, locator):
            """Пошук елемента за локатором"""
            return self.driver.find_element(*locator)

        def find2(self, locator):
            element = self.driver.find_element(*locator)
            return element



        def do_click(self, locator, timeout=10):                    #на кожному блоці важливі відступи try - except , бо я кщо на одному рівні то прицює незалежно одни від одного
#            for locator in locators:
            time.sleep(1)
            try:
                WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator)).click()
                print(f"✅ Успішно клікнули по локатору: {locator} (element_to_be_clickable)")
                time.sleep(2)
                return
            except TimeoutException:
                print(f"⏳ Час очікування вичерпано для клікабельності елемента {locator}. Пробуємо другий метод.")


                try:
                    WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator)).click()
                    print(f"✅ Успішно клікнули по локатору: {locator} (visibility_of_element_located)")
                    time.sleep(2)
                    return
                except TimeoutException:
                    print(f"⏳ Час очікування вичерпано для видимості елемента {locator}.  Пробуємо третій метод.")


                    try:
                        WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator)).click()
                        print(f"✅ Успішно клікнули по локатору: {locator} (presence_of_element_located)")
                        time.sleep(2)
                        return
                    except TimeoutException:
                        print(f"⏳ Час очікування вичерпано для видимості елемента {locator}. Не вдалося клікнути.")
            time.sleep(1)

        def open_new_tab(self, url):
                self.driver.execute_script(f"window.open('{url}')")  # Відкриваємо друге вікно браузера
                handles = self.driver.window_handles  # Отримуємо список усіх вікон
                self.driver.switch_to.window(handles[1])


        def switch_to_tab(self, index):
                self.driver.switch_to.window(self.driver.window_handles[index])



        def loading_wheel(self, url):  # ждать пока не пропадет колесо при добавлении в карту и на шипинг страницах
                pass


        def do_send_keys(self, locator, value, timeout=5):
#               self.wait_for_page_load()
                WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((locator))).send_keys(value)
                time.sleep(2)








        def wait(self, locator, timeout=5):
            try:
                WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
            except TimeoutException:
                print(f"⏳ Час очікування вичерпано для клікабельності елемента {locator}. Пробуємо другий метод.")

                try:
                    WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
                except TimeoutException:
                    print(f"⏳ Час очікування вичерпано для видимості елемента {locator}. Пробуємо третій метод.")

                    try:
                        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
                    except TimeoutException:
                        print(f"⏳ Час очікування вичерпано для видимості елемента {locator}. Не вдалося клікнути.")
            time.sleep(2)



        def do_wait_func(self, func):
#                WebDriverWait(self.driver, timeout).until(func)
                pass


#        def wait_for_page_load(self, timeout=10):
#                WebDriverWait(self.driver, timeout).until(
#                        lambda d: d.execute_script("return document.readyState") == "complete")            #Очікує повного завантаження сторінки, включно з JavaScript#




       # def open(self, driver):
                #self.driver.get(self.url)


#        def do_click(self, locator, timeout=10, implicit_wait=5):
#               self.wait_for_page_load()
#                self.driver.implicitly_wait(implicit_wait)                                                      # Встановлюємо неявне очікування тільки для цього методу
#                WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator)).click()          # Явне очікування, поки елемент не стане клікабельним


#        def do_click(self, locator, timeout=5):
#                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator)).click()

