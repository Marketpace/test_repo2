from API_pages.API_BasePage import BaseApiPage


class LoginApiPage(BaseApiPage):

    def login(self, login, password):
        endpoint = "/cashier/signin"
        data = {
            "login": login,
            "password": password
        }
        response = self.post(endpoint, data)
        return response

