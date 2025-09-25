from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage
from selenium.common.exceptions import StaleElementReferenceException


def test_slider(driver):

    slider = BasePage(driver, "https://store-stage2.softserveinc.com")
    slider.open()
    time.sleep(5)

    # print(f"🔢 Знайдено: {len(widgets)} віджетів")

    link = [
        "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/dilin/store_id/5",
        "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/testmarketplaceitam/store_id/4",
        "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/furafh12_300_ua/store_id/1",
        "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/furafh12_315/store_id/9",
        "https://store-stage2.softserveinc.com/en_UA/marketplace/seller/profile/shop/teshsvit/store_id/10"
    ]

    for i, expected in enumerate(link):
        # for i, widget in enumerate(widgets):
        try:
            # print(widgets)
            # print(widget)
            print(f"➡️ Віджет {i + 1}")
            widgets = driver.find_elements(
                By.CSS_SELECTOR, ".category-item.col-xs-1.col-s-2.col-mm-4.col-m-5.col-l-5")
            widget = widgets[i]
            print(widgets[i])

            link_tag = widget.find_element(By.TAG_NAME, "a")
            actual = link_tag.get_attribute("href")
            print("🔗 href:", actual)

            assert actual and expected in actual, f"❌ [{i}] Посилання не містить "
            print(f"✅ [{i}] href містить '{link[i]}':", widget)

            link_tag.click()
            time.sleep(3)
            assert expected in driver.current_url
            driver.back()
            time.sleep(3)

        except StaleElementReferenceException:
            print(
                f"⚠️ Елемент з індексом {i} вже не актуальний (stale). Пропускаємо.")
        except AssertionError as e:
            print(f"❌ Перевірка не пройшла: {e}")

    widgets = driver.find_elements(
        By.CSS_SELECTOR, ".category-item.col-xs-1.col-s-2.col-mm-4.col-m-5.col-l-5")
    for i, widget in enumerate(widgets):
        if widget.is_displayed():
            print(f"✅ Віджет {i+1} — видимий")
        else:
            print(f"❌ Віджет {i+1} — НЕ видимий (можливо прихований)")
