from abc import ABC, abstractmethod



class AbstractPageFactory(ABC):
    @abstractmethod
    def get_login_page(self): pass

    @abstractmethod
    def get_product_form(self): pass