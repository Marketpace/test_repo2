


                           #не працює з вебдрайвером, тому немає наслідування

class Product:
    def __init__(self, name, price, sku, analytic, visibility, legal_entity, location,category, AttributeSet, brand, model, processor, ram, type_Of_disk_drive, ddc,screen_resolution,panel_type,interfaces):
        self.name = name
        self.price = price
        self.sku = sku
        self.analytic = analytic
        self.visibility = visibility
        self.legal_entity = legal_entity
        self.location = location
        self.category = category
        self.AttributeSet = AttributeSet
        self.brand = brand
        self.model = model
        self.processor = processor
        self.ram = ram
        self.type_Of_disk_drive = type_Of_disk_drive
        self.ddc = ddc
        self.screen_resolution = screen_resolution
        self.panel_type = panel_type
        self.interfaces = interfaces


class ProductBuilder:
    def __init__(self):
        self.name = None
        self.price = 10.0
        self.sku = None
        self.analytic = None
        self.visibility = None
        self.legal_entity = None
        self.location = None
        self.category = None
        self.AttributeSet = None
        self.brand = None
        self.model = None
        self.processor = None
        self.ram = None
        self.type_Of_disk_drive = None
        self.ddc = None
        self.screen_resolution = None
        self.panel_type = None
        self.interfaces = None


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

    def with_legal_entity(self, legal_entity):
        self.legal_entity = legal_entity
        return self

    def with_location(self, location):
        self.location = location
        return self

    def with_category(self, parent_value, child_value):
        self.category = (parent_value, child_value)
        return self

    def with_attribute_set(self, label):
        self.AttributeSet = label
        return self


    def with_brand(self, brand):
        self.brand = brand
        return self

    def with_model(self, model):
        self.model = model
        return self

    def with_processor(self, processor):
        self.processor = processor
        return self

    def with_ram(self, ram):
        self.ram = ram
        return self

    def with_type_Of_disk_drive(self, type_Of_disk_drive):
        self.type_Of_disk_drive = type_Of_disk_drive
        return self

    def with_ddc(self, ddc):
        self.ddc = ddc
        return self

    def with_screen_resolution(self, screen_resolution):
        self.screen_resolution = screen_resolution
        return self

    def with_panel_type(self, panel_type):
        self.panel_type = panel_type
        return self

    def with_interfaces(self, interfaces):
        self.interfaces = interfaces
        return self


    def build(self):
        return Product(self.name, self.price, self.sku, self.analytic, self.visibility, self.legal_entity,self.location, self.category, self.AttributeSet,self.brand,self.model,self.processor,self.ram,self.type_Of_disk_drive,self.ddc,self.screen_resolution,self.panel_type,self.panel_type)

