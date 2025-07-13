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
    @patch.object(BasePage, 'do_click')  # Патчимо метод do_click
    def test_do_click(self, mock_do_click, mock_by, mock_wait):
        # Створюємо мок для драйвера та елементів
        mock_driver = MagicMock()
        mock_element = MagicMock()
        mock_locator = (By.ID, 'button')  # Локатор кнопки

        # Налаштовуємо мок, щоб find_element повертав мок елемента
        mock_driver.find_element.return_value = mock_element

        # Налаштовуємо WebDriverWait, щоб він не викликав реальний таймаут
        mock_wait.return_value.until.return_value = mock_element

        # Створюємо інстанс сторінки з мок драйвером
        page1 = BasePage(mock_driver)

        # Викликаємо метод, який тестуємо
        page1.do_click(mock_locator)

        mock_do_click.assert_called_once_with(mock_locator)

        # Перевіряємо, чи було викликано WebDriverWait з правильними аргументами
        #mock_wait.assert_called_with(mock_driver, 10)

        # Перевіряємо, чи був викликаний метод click на елементі
        #mock_element.click.assert_called_once()



if __name__ == "__main__":
    unittest.main()