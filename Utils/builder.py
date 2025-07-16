


                           #не працює з вебдрайвером, тому немає наслідування

class Product:
    def __init__(self, name, price, sku, analytic, visibility, AttributeSet):
        self.name = name
        self.price = price
        self.sku = sku
        self.analytic = analytic
        self.visibility = visibility
        self.AttributeSet = AttributeSet


class ProductBuilder:
    def __init__(self):
        self.name = None
        self.price = 10.0
        self.sku = None
        self.analytic = None
        self.visibility = None
        self.AttributeSet = None


    def with_name(self, name):
        self.name = name
        return self

    def analytic_name(self, analytic):
        self.analytic = analytic
        return self

    def with_price(self, price):
        self.price = price
        return self

    def with_sku(self, sku):
        self.sku = sku
        return self


    def with_visibility(self, visibility):
        self.visibility = visibility
        return self


    def with_attribute_set(self, label):
        self.AttributeSet = label
        return self

    def build(self):
        return Product(self.name, self.price, self.sku, self.analytic, self.visibility, self.AttributeSet)