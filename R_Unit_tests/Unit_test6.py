import unittest
from datetime import datetime


def is_valid_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


class TestIsValidDate(unittest.TestCase):

    def test_valid_date(self):
        self.assertTrue(is_valid_date("2022-05-15"))
        self.assertFalse(is_valid_date("2022-15-05"))

    def test_empty_date(self):
        self.assertFalse(is_valid_date(""))


if __name__ == "__main__":
    unittest.main()