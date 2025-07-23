import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))       # коли через термінал не запускаю і не бачить корененвий sys.ini
#from drivers.Singleton_pattern import ChromeDriverSingleton # Ваш Singleton драйвер
import time
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from Loger_Config.Logger_Configuration import logger
from selenium.webdriver.chrome.options import Options as Options







@pytest.fixture(params=["chrome"], autouse=False, scope="function")    # autouse - когда будет одиничный тест по driver incognito, то что бы не открывался тоже
def chrome_driver(request):

    test_name = request.node.name
    start_time = datetime.now()
    logger.info(f"🚀 Запуск тесту: {test_name} | Старт: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")

    browser_name = request.param  # Ось тут параметризація
    run_remote = False  # 👉 Ось тут ставимо True якщо хочемо запуск через Docker (через Remote)


    headless_mode = os.getenv("HEADLESS","false") == "true"  # Якщо HEADLESS встановлено в true, використовуємо headless режим

    if browser_name == "chrome":
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--force-device-scale-factor=1")
        chrome_options.add_argument("--high-dpi-support=1")

        prefs = {                                                      #для скачування xml
            "safebrowsing.enabled": True
        }
        chrome_options.add_experimental_option("prefs", prefs)

        # Включити headless, якщо це вказано у змінній середовища
        if headless_mode:
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--no-sandbox")

#        chrome_options.add_argument("--headless")                      # Запустити без графічного інтерфейсу (для серверів, Docker)
        chrome_options.add_argument("--disable-dev-shm-usage")         #Виправити падіння через пам'ять
        chrome_options.add_argument("--no-sandbox")                    #Виправити проблеми доступу в Docker
        chrome_options.add_argument("--disable-gpu")                   #Вимкнути GPU, який не потрібен в контейнері

        if run_remote:
            driver = webdriver.Remote(
                command_executor="http://localhost:4444/wd/hub",
                options=chrome_options
            )
        else:
            driver = webdriver.Chrome(options=chrome_options)



    elif browser_name == "edge":
        edge_options = EdgeOptions()
        edge_options.add_argument("--start-maximized")
        driver = webdriver.Edge(options=edge_options)

    elif browser_name == "firefox":

        firefox_options = FirefoxOptions()
        # Додаємо профіль для масштабу
        firefox_options.set_preference("layout.css.devPixelsPerPx", "0.9")

        driver = webdriver.Firefox(options=firefox_options)
        driver.maximize_window()
#        driver.set_window_size(1600, 900)


    else:
        raise ValueError(f"❌ Невідомий браузер: {browser_name}")

    driver.implicitly_wait(8)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)

    yield driver

    driver.quit()

    end_time = datetime.now()
    test_duration = end_time - start_time
    test_duration_seconds = test_duration.total_seconds()
    logger.info(f"🟢 Завершено тест: {test_name} | Завершення: {end_time.strftime('%Y-%m-%d %H:%M:%S')} | Час виконання: {test_duration_seconds:.2f} секунд")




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


@pytest.fixture()
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")  # Відкривати браузер у повноекранному режимі
    chrome_options.add_argument("--force-device-scale-factor=1")  # Встановлює масштаб у 100%
    chrome_options.add_argument("--high-dpi-support=1")  # Для коректного рендерингу



    driver = webdriver.Chrome(options=chrome_options)
#   driver.get("https://store-stage2.softserveinc.com")    не треба , бо є в BasePage

    driver.implicitly_wait(8)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    yield driver
    driver.quit()




#@pytest.fixture(scope="session")  # scope="session" - драйвер створюється один раз на всю сесію. В звичайному драйвері створюєтсья кожний раз при запуску нового теста
#def singleton_driver():
#    driver = ChromeDriverSingleton.get_instance()
#    yield driver
    # Можна не закривати драйвер, якщо використовуєте його протягом всієї сесії
    # driver.quit()




@pytest.fixture(params=["chrome"], autouse=False, scope="module")    # autouse - когда будет одиничный тест по driver incognito, то что бы не открывался тоже
def chrome_driver2(request):

    test_name = request.node.name
    start_time = datetime.now()
    logger.info(f"🚀 Запуск тесту: {test_name} | Старт: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")

    browser_name = request.param  # Ось тут параметризація
    run_remote = False  # 👉 Ось тут ставимо True якщо хочемо запуск через Docker (через Remote)

    if browser_name == "chrome":
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--force-device-scale-factor=1")
        chrome_options.add_argument("--high-dpi-support=1")

#        chrome_options.add_argument("--headless")                      # Запустити без графічного інтерфейсу (для серверів, Docker)
        chrome_options.add_argument("--disable-dev-shm-usage")         #Виправити падіння через пам'ять
        chrome_options.add_argument("--no-sandbox")                    #Виправити проблеми доступу в Docker
        chrome_options.add_argument("--disable-gpu")                   #Вимкнути GPU, який не потрібен в контейнері

        if run_remote:
            driver = webdriver.Remote(
                command_executor="http://localhost:4444/wd/hub",
                options=chrome_options
            )
        else:
            driver = webdriver.Chrome(options=chrome_options)



    elif browser_name == "edge":
        edge_options = EdgeOptions()
        edge_options.add_argument("--start-maximized")
        driver = webdriver.Edge(options=edge_options)

    elif browser_name == "firefox":

        firefox_options = FirefoxOptions()
        # Додаємо профіль для масштабу
        firefox_options.set_preference("layout.css.devPixelsPerPx", "0.9")

        driver = webdriver.Firefox(options=firefox_options)
        driver.maximize_window()
#        driver.set_window_size(1600, 900)


    else:
        raise ValueError(f"❌ Невідомий браузер: {browser_name}")

    driver.implicitly_wait(8)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)

    yield driver

    driver.quit()

    end_time = datetime.now()
    test_duration = end_time - start_time
    test_duration_seconds = test_duration.total_seconds()
    logger.info(f"🟢 Завершено тест: {test_name} | Завершення: {end_time.strftime('%Y-%m-%d %H:%M:%S')} | Час виконання: {test_duration_seconds:.2f} секунд")
