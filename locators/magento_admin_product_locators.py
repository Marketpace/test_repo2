from selenium.webdriver.common.by import By


class MagentoAdminProductLocators:
    # не бачить локатори звідси , тому вони на сторінці паттерну
    CATEGORY_MAP = {
        "Electronics": (By.XPATH,
                        "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]/div/div[2]/ul/li/ul/li[3]/div/div"),
        "Desktop": (By.XPATH,
                    "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]/div/div[2]/ul/li/ul/li[3]/ul/li[1]/div/label"),
        "Phones": (By.XPATH, "//label[normalize-space(text())='Phones']/preceding-sibling::input"),
    }

    CATALOG = (By.XPATH, "/html/body/div[2]/nav/ul/li[4]/a")
    PRODUCTS = (
        By.XPATH, "/html/body/div[2]/nav/ul/li[4]/div/ul/li[1]/div/ul/li[1]/a")
    ADD = (
        By.XPATH, "/html/body/div[2]/main/div[1]/div[2]/div/div/div/button[1]")
    PRODUCT_NAME = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/div[2]/div[2]/input")
    ANALYTIC = (By.NAME, "product[analytic_name]")
    PRICE = (By.NAME, "product[price]")
    SKU = (By.ID, "sku")
    SAVE_BUTTON = (By.ID, "save")  # 🔄 або data-ui-id
    VISIBILITY = (By.NAME, "product[visibility]")
    LEGAL_ENTITY = (By.NAME, "product[ss_legal_entity]")
    LOCATION = (By.NAME, "product[ss_location]")
    CATEGORY = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/fieldset[3]/div/div[1]/div[2]")
    ATTRIBUTE_SET_DROPDOWN = (
        By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[2]/div[1]/div/fieldset/div[12]/div[2]/div/div[1]")
    BRAND = (By.NAME, "product[brand]")
    MODEL = (By.NAME, "product[model]")
    PROCESSOR = (By.NAME, "product[processor]")
    RAM = (By.NAME, "product[ram]")
    TYPE_OF_DISK_DRIVE = (By.NAME, "product[type_of_disk_drive]")
    DDC = (By.NAME, "product[disk_drive_capacity]")
    SCREEN_RESOLUTION = (By.NAME, "product[screen_resolution]")
    PANEL_TYPE = (By.NAME, "product[panel_type]")
    INTERFACES = (By.NAME, "product[monitor_interfaces]")

# <option data-title="Display Port" value="5635">Display Port</option>
#
