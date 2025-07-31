from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import Select
import configparser
from Loger_Config.Logger_Configuration import logger
import os
from typing import Optional
from selenium.webdriver.remote.webdriver import WebDriver
import allure


class BasePage:

        def __init__(self, driver: WebDriver, url: Optional[str] = None, implicit_wait=5) -> None:
            self.driver = driver
            self.driver.implicitly_wait(implicit_wait)

            if url is None:  # Якщо URL не передано
                # Читання конфігураційного файлу
                self.config = configparser.ConfigParser()
                self.config.read('C:/Users/hbilo/Desktop/P/pythonProject1/Config/config.ini')
                country = os.getenv("COUNTRY", "ua")                              # Якщо COUNTRY не задано, використовуємо 'ua',      з пейдж лоадера
                #country = get_country()  # ось тут
                self.url = self.config['urls'][country]  # Видаляємо зайві пробіли та лапки

            else:
                print("URL передано явно")
                self.url = url  # Якщо URL передано, використовуємо його

        def open(self) -> None:
            self.driver.get(self.url)  # Відкриваємо сайт з отриманим URL
            logger.info(f"🌐 Відкрито сторінку: {self.url}")  # Лог для перевірки

        def find3(self, locator):
            """Пошук елемента за локатором"""
            return self.driver.find_element(*locator)

        def find2(self, locator):
            element = self.driver.find_element(*locator)
            return element

        def get_text(self, locator):
            return self.driver.find_element(*locator).text


        def highlight(self, locator):
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].style.border='3px solid red'", element)
            return element


        def find(self, locator, timeout=10):
            """Очікує появу елемента та повертає його."""
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )




        @allure.step("Клік по елементу {locator}")
        def do_click(self, locator, timeout=10):                    #на кожному блоці важливі відступи try - except , бо я кщо на одному рівні то прицює незалежно одни від одного
#            for locator in locators:

            #time.sleep(1)

            print("до кліку")
            try:
                logger.debug(f"🔍Перевірка на клікабельність елемента: {locator} з таймаутом {timeout} секунд.")
                WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator)).click()
                logger.info(f"✅ Успішно клікнули по локатору: {locator} (element_to_be_clickable)")
                #time.sleep(2)
                return
            except TimeoutException:
                logger.warning(f"⏳ Час очікування вичерпано для клікабельності елемента {locator}. Пробуємо другий метод.")


                try:
                    WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator)).click()
                    logger.info(f"✅ Успішно клікнули по локатору: {locator} (visibility_of_element_located)")
                    #time.sleep(2)
                    return
                except TimeoutException:
                    logger.warning(f"⏳ Час очікування вичерпано для видимості елемента {locator}.  Пробуємо третій метод.")


                    try:
                        WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator)).click()
                        logger.info(f"✅ Успішно клікнули по локатору: {locator} (presence_of_element_located)")
                        #time.sleep(2)
                        return
                    except TimeoutException:
                        logger.error(f"🟠 Час очікування вичерпано для видимості елемента {locator}. Не вдалося клікнути.")
                        self.driver.save_screenshot("screenshots/error_click.png")
                        logger.error("📸 Скріншот збережено: screenshots/error_click.png")

            #time.sleep(1)






        def open_new_tab(self, url):
                self.driver.execute_script(f"window.open('{url}')")  # Відкриваємо друге вікно браузера
                handles = self.driver.window_handles  # Отримуємо список усіх вікон
                self.driver.switch_to.window(handles[1])





        def highlight_element(self, element):
            """Підсвічує елемент жовтим кольором."""
            self.driver.execute_script("arguments[0].style.border='3px solid yellow'", element)


        def do_click1(self, locator_or_list, timeout=10):
            """
            Якщо переданий tuple — клікає по ньому з 3-ма стратегіями.
            Якщо переданий list — перебирає всі локатори, кожен перевіряє з 3-ма стратегіями.
            """

            # Якщо передано один локатор (tuple) — робимо список з одного елемента
            locators = locator_or_list if isinstance(locator_or_list, list) else [locator_or_list]

            for locator in locators:
                print("До кліку")
                try:
                    logger.debug(f"🔍Перевірка на клікабельність елемента: {locator} з таймаутом {timeout} секунд.")
                    # 1️⃣ Перевірка клікабельності
                    el = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
                    self.highlight_element(el)
                    el.click()
                    logger.info(f"✅ Успішно клікнули по локатору: {locator} (element_to_be_clickable)")
                    #time.sleep(1)
                    return
                except TimeoutException:
                    logger.warning(f"⏳ Час очікування вичерпано для клікабельності елемента {locator}. Пробуємо другий метод.")

                    try:
                        # 2️⃣ Перевірка видимості
                        el = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
                        self.highlight_element(el)
                        el.click()
                        print(f"✅ Клік по локатору: {locator} (visible)")
                        #time.sleep(1)
                        return
                    except TimeoutException:
                        print(f"⚠️ {locator} не видимий, пробуємо presence...")

                        try:
                            # 3️⃣ Перевірка присутності
                            el = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
                            self.highlight_element(el)
                            el.click()
                            print(f"✅ Клік по локатору: {locator} (presence)")
                            #time.sleep(1)
                            return
                        except TimeoutException:
                            print(f"❌ {locator} не спрацював, пробуємо наступний локатор...")

                    print("🛑 Жоден з локаторів не спрацював")
            #time.sleep(1)






        def wait_for_spinner_to_disappear(self, spinner_locator, timeout=10):
            """
            Чекає, поки переданий локатор спінера зникне зі сторінки.
            spinner_locator — tuple, наприклад (By.CSS_SELECTOR, ".loading-mask")
            """
            try:
                WebDriverWait(self.driver, timeout).until(
                    EC.invisibility_of_element_located(spinner_locator)
                )
                logger.info(f"✅ Спінер {spinner_locator} зник")
            except TimeoutException:
                logger.warning(f"⚠️ Спінер {spinner_locator} не зник вчасно")






        def switch_to_tab(self, index):
                self.driver.switch_to.window(self.driver.window_handles[index])
                logger.info(f"🔄 Перехід на вкладку з індексом {index}")






        def loading_wheel(self, url):  # ждать пока не пропадет колесо при добавлении в карту и на шипинг страницах
                pass


        def do_send_keys(self, locator, value, timeout=5):
#               self.wait_for_page_load()
                element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
                #self.highlight_element(element)
                element.clear()
                element.send_keys(value)
                logger.info(f"⌨️ Введено значення '{value}' у поле {locator}")
                #time.sleep(2)


        def do_select(self, locator, value):
            select_element = self.driver.find_element(*locator)
            Select(select_element).select_by_value(value)
            logger.info(f"📌 Обрано значення '{value}' у селекті {locator}")



        def wait(self, locator, timeout=5):
            try:
                WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
                logger.info(f"✅ Елемент {locator} став клікабельним")
            except TimeoutException:
                logger.warning(f"⚠️ Час очікування вичерпано для клікабельності {locator}. Пробуємо інші стратегії...")

                try:
                    WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
                    logger.info(f"✅ Елемент {locator} з'явився в DOM")
                except TimeoutException:
                    logger.warning(f"⏳ Час очікування вичерпано для видимості елемента {locator}. Пробуємо третій метод.")

                    try:
                        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
                        logger.info(f"✅ Елемент {locator} став видимим")
                    except TimeoutException:
                        logger.error(f"⏳ Час очікування вичерпано для видимості елемента {locator}. Не вдалося клікнути.")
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




# def test_debug():
#     driver = webdriver.Chrome()
#     driver.get("https://google.com")
#     search = driver.find_element(By.NAME, "q")  # ← тут breakpoint
#     search.send_keys("debug")
#     driver.quit()
#
# if __name__ == "__main__":
#     test_debug()

