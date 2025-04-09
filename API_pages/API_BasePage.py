
import requests


class BaseApiPage:


    BASE_URL = "https://api.checkbox.ua/api/v1"

    def post(self, endpoint, data=None, headers=None):
        url = f"{self.BASE_URL}{endpoint}"
        return requests.post(url, json=data, headers=headers)

    def get(self, endpoint, headers=None):
        url = f"{self.BASE_URL}{endpoint}"
        return requests.get(url, headers=headers)