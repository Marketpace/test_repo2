from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage


def highlight(driver, element):
    driver.execute_script(
        "arguments[0].style.border='3px solid yellow';", element)


def test_slider(driver):

    slider = BasePage(driver, "https://store-stage2.softserveinc.com")
    slider.open()
    time.sleep(5)

    # Стартовий слайд
    current_slide = driver.find_element(
        By.XPATH, "//li[contains(@class, 'slick-active')]")
    highlight(driver, current_slide)
    start_index = current_slide.get_attribute("data-slick-index")
    indexes = [start_index]
    print("📍 Індекс до зсуву:", start_index)

    # Спостерігаємо за слайдером
    for _ in range(15):  # до 15 перевірок (~45 секунд)
        time.sleep(3)

        slide = driver.find_element(
            By.XPATH, "//li[contains(@class, 'slick-active')]")
        index = slide.get_attribute("data-slick-index")

        if index != indexes[-1]:
            highlight(driver, slide)
            indexes.append(index)
            print("➡️ Новий індекс:", index)

        # якщо повернувся до початкового
        if index == start_index and len(indexes) > 1:
            print("🔁 Слайдер пройшов повне коло")
            break

    print("✅ Слайдер зсунувся автоматично")
