import unittest
from unittest.mock import MagicMock, patch
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from Base.BasePage import BasePage
import time


class TestMyPage(unittest.TestCase):

    @patch('selenium.webdriver.support.ui.WebDriverWait')
    @patch('selenium.webdriver.common.by.By')
    @patch.object(BasePage, 'do_send_keys')  # Патчимо метод do_click
    def test_do_click(self, mock_do_send_keys, mock_by, mock_wait):
        # Створюємо мок для драйвера та елементів
        mock_driver = MagicMock()
        mock_element = MagicMock()
        mock_locator = (By.ID, 'button')  # Локатор кнопки
        mock_val = "test"

        # Налаштовуємо мок, щоб find_element повертав мок елемента
        mock_driver.find_element.return_value = mock_element

        # Налаштовуємо WebDriverWait, щоб він не викликав реальний таймаут
        mock_wait.return_value.until.return_value = mock_element

        # Створюємо інстанс сторінки з мок драйвером
        page1 = BasePage(mock_driver)

        # Викликаємо метод, який тестуємо
        page1.do_click(mock_locator)
        page1.do_send_keys(mock_locator,mock_val)

        # Перевіряємо, чи було викликано метод do_send_keys з правильними аргументами
        mock_do_send_keys.assert_called_once_with(mock_locator,mock_val)



if __name__ == "__main__":
    unittest.main()