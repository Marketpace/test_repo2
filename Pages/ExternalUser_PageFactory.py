from selenium.webdriver.common.by import By
from Base.BasePage import BasePage

class LoginPage(BasePage):
    def __init__(self, driver):
        self.driver = driver

    # Локатори
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login")

    # Елементи через @property
    @property
    def username_field(self):
        return self.driver.find_element(*self.USERNAME_INPUT)

    @property
    def password_field(self):
        return self.driver.find_element(*self.PASSWORD_INPUT)

    @property
    def login_button(self):
        return self.driver.find_element(*self.LOGIN_BUTTON)

    # Дія
    def login(self, username, password):
        self.username_field.send_keys(username)
        self.password_field.send_keys(password)
        self.login_button.click()

