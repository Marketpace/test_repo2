import unittest


# Функція для перевірки логіна
def login(username: str, password: str) -> bool:
    correct_username = "testuser"
    correct_password = "password123"

    if username == correct_username and password == correct_password:
        return True
    return False


class TestLoginFunction(unittest.TestCase):

    def test_valid_login(self):
        # Правильні дані для логіну
        self.assertTrue(login("testuser", "password123"))

    def test_invalid_username(self):
        # Невірний логін
        self.assertFalse(login("wronguser", "password123"))

    def test_invalid_password(self):
        # Невірний пароль
        self.assertFalse(login("testuser", "wrongpassword"))

    def test_invalid_login(self):
        # Невірний логін і пароль
        self.assertFalse(login("wronguser", "wrongpassword"))

    def test_empty_fields(self):
        # Порожні поля
        self.assertFalse(login("", ""))
        self.assertFalse(login("testuser", ""))
        self.assertFalse(login("", "password123"))


if __name__ == "__main__":
    unittest.main()