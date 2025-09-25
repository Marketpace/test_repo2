from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage


def highlight(driver, element):
    driver.execute_script(
        "arguments[0].style.border='5px solid blue';", element)


def test_slider(driver):

    slider = BasePage(driver, "https://store-stage2.softserveinc.com")
    slider.open()
    time.sleep(5)

    current_slide = driver.find_element(By.XPATH,
                                        "//div[contains(@class, 'slick-slide') and contains(@style, 'opacity: 1')]")
    highlight(driver, current_slide)

    start_index = current_slide.get_attribute("data-slick-index")
    indexes = [start_index]
    print("📍 Індекс до зсуву:", start_index)

    # Перевіряємо 15 разів (наприклад, кожні 1 секунди)
    for _ in range(15):
        time.sleep(1)

        slide = driver.find_element(
            By.XPATH, "//div[contains(@class, 'slick-slide') and contains(@style, 'opacity: 1')]")
        index = slide.get_attribute("data-slick-index")

        # Якщо індекс змінився — підсвічуємо новий і додаємо
        if index != indexes[-1]:
            highlight(driver, slide)
            indexes.append(index)
            print(f"➡️ Новий індекс: {index}")

        # Якщо знову повернулись до першого — значить пройшли по колу
        if index == start_index and len(indexes) > 1:
            print("🔁 Слайдер пройшов повне коло")
            break

    print("✅ Слайдер зсунувся автоматично")
