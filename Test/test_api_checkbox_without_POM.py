import requests
import pytest


# 1. Тест для авторизації та отримання токена
def test_login_valid_user():
    # Дані для авторизації
    login = "test_otogjxzmq"
    password = "test_otogjxzmq"

    url = "https://api.checkbox.ua/api/v1/cashier/signin"
    data = {
        "login": login,
        "password": password
    }

#    requests.post(url,json=data)

    # Надсилаємо POST запит для авторизації
    response = requests.post(url, json=data)

    # Перевіряємо, чи отримано правильний статус
    assert response.status_code == 200, f"Не вдалося авторизуватися. Статус: {response.status_code}"

    # Отримуємо токен з відповіді
    token = response.json().get("access_token")
    assert token is not None, "Токен не отримано!"


# 2. Тест для отримання інформації про касира
def test_get_cashier_info():
    # Логін та пароль
    login = "test_otogjxzmq"
    password = "test_otogjxzmq"

    url = "https://api.checkbox.ua/api/v1/cashier/signin"
    data = {
        "login": login,
        "password": password
    }

    # Надсилаємо POST запит для авторизації
    response = requests.post(url, json=data)

    # Перевіряємо, чи отримано правильний статус
    assert response.status_code == 200, f"Не вдалося авторизуватися. Статус: {response.status_code}"

    # Отримуємо токен з відповіді
    token = response.json().get("access_token")
    assert token is not None, "Токен не отримано!"

    # Тепер використовуємо отриманий токен для запиту інформації про касира
    url = "https://api.checkbox.ua/api/v1/cashier/me"
    headers = {"Authorization": f"Bearer {token}"}

    # Надсилаємо GET запит для отримання інформації
    response = requests.get(url, headers=headers)

    # Перевіряємо статус відповіді
    assert response.status_code == 200, f"Не вдалося отримати інформацію. Статус: {response.status_code}"

    # Перевіряємо наявність ключових даних в відповіді
    cashier_info = response.json()
    print(cashier_info)


# 2. Тест для отримання інформації про касу
def test_get_shift_info():
    # Логін та пароль
    login = "test_otogjxzmq"
    password = "test_otogjxzmq"

    url = "https://api.checkbox.ua/api/v1/cashier/signin"
    data = {
        "login": login,
        "password": password
    }

    # Надсилаємо POST запит для авторизації
    response = requests.post(url, json=data)

    # Перевіряємо, чи отримано правильний статус
    assert response.status_code == 200, f"Не вдалося авторизуватися. Статус: {response.status_code}"

    # Отримуємо токен з відповіді
    token = response.json().get("access_token")
    assert token is not None, "Токен не отримано!"

    # Тепер використовуємо отриманий токен для запиту інформації про касира
    url = "https://api.checkbox.ua/api/v1/shifts"
    headers = {"Authorization": f"Bearer {token}"}

    # Надсилаємо GET запит для отримання інформації
    response = requests.get(url, headers=headers)

    # Перевіряємо статус відповіді
    assert response.status_code == 200, f"Не вдалося отримати інформацію. Статус: {response.status_code}"

    # Перевіряємо наявність ключових даних в відповіді
    cashier_info = response.json()
    print(cashier_info)


