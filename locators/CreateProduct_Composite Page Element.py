class ProductForm:
    def __init__(self, driver):
        self.driver = driver

    @property
    def product_name(self):
        return self.driver.find_element(*ProductPageLocators.ProductName)

    @property
    def product_price(self):
        return self.driver.find_element(*ProductPageLocators.ProductPrice)

    @property
    def product_category(self):
        return self.driver.find_element(*ProductPageLocators.ProductCategory)

    @property
    def product_quantity(self):
        return self.driver.find_element(*ProductPageLocators.ProductQuantity)

    @property
    def release_date(self):
        return self.driver.find_element(*ProductPageLocators.ReleaseDate)

    @property
    def available_checkbox(self):
        return self.driver.find_element(*ProductPageLocators.AvailableCheckbox)

    def fill_product_details(self, name, price, category, quantity, date, available):
        self.product_name.send_keys(name)
        self.product_price.send_keys(price)
        self.product_category.send_keys(category)
        self.product_quantity.send_keys(quantity)
        self.release_date.send_keys(date)


         #в тесті
def test_create_product(driver):
    page = ProductForm(driver)

    page.fill_product_details(
        name="Laptop HP ProBook 440 G7",
        price="1000",
        category="Laptops",
        quantity="50",
        date="2023-05-01",
        available=True
    )

