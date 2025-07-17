from selenium.webdriver.common.by import By
import time
from base.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains





def test_category(driver):

    Categor = BasePage(driver, "https://store-stage2.softserveinc.com")
    Categor.open()
    time.sleep(5)

    # Знаходимо головну категорію
    main_category = driver.find_element(By.CSS_SELECTOR, ".level0.nav-1.category-item")

    # Наводимо курсор миші
    ActionChains(driver).move_to_element(main_category).perform()

    # Чекаємо, поки з’являться підкатегорії
    time.sleep(2)

    # Шукаємо підкатегорії усередині цієї категорії
    sub_items = main_category.find_elements(By.CSS_SELECTOR, "ul li")
    actual_names = []
    print(f"🔢 Знайдено {len(sub_items)} підкатегорій:")
    for i, sub in enumerate(sub_items, start=1):
        title = sub.text.strip()
        print(f"➡️ Підкатегорія {i}: {title}")
        actual_names.append(title)


    # === КРОК 4: Очікувані назви (за потреби змінюй)
    expected_names = [
        "Accessories",
        "Clothes",
        "Patches",
        "Presents"
    ]

    # === КРОК 5: Перевірка
    assert actual_names == expected_names, (
        f"❌ Назви підкатегорій не збігаються!\n"
        f"Очікувано: {expected_names}\nОтримано: {actual_names}"
    )

    print("✅ Назви підкатегорій повністю збігаються з очікуваними.")






    time.sleep(2)
    # Знаходимо головну категорію
    main_category = driver.find_element(By.CSS_SELECTOR, ".level0.nav-4.category-item")
    sub_category = driver.find_element(By.CSS_SELECTOR,"li.nav-4-4")

    # Наводимо курсор миші
    ActionChains(driver).move_to_element(main_category).perform()
    time.sleep(1)
    ActionChains(driver).move_to_element(sub_category).perform()
    # Чекаємо, поки з’являться підкатегорії
    time.sleep(1)

    # Шукаємо підкатегорії усередині цієї категорії
    sub_items = main_category.find_elements(By.CSS_SELECTOR, "ul li")
    actual_names = []
    print(f"🔢 Знайдено {len(sub_items)} підкатегорій:")
    for i, sub in enumerate(sub_items, start=1):
        raw_text = sub.get_attribute("innerText")
        title = raw_text.split("\n")[0].strip()
        actual_names.append(title)
        print(f"➡️ Підкатегорія {i}: {title}")

    # === КРОК 4: Очікувані назви (за потреби змінюй)
    expected_names = [
        "Desktops",
        "Laptops",
        "Monitors",
        "Network equipment",
        "Switches",
        "Home Appliances",
        "Accessories and Components",
    ]

    # === КРОК 5: Перевірка
    assert actual_names == expected_names, (
        f"❌ Назви підкатегорій не збігаються!\n"
        f"Очікувано: {expected_names}\nОтримано: {actual_names}"
    )

    print("✅ Назви підкатегорій повністю збігаються з очікуваними.")

