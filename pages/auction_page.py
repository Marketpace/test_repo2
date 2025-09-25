import time
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from base.base_page import BasePage
from locators.auction_page_locators import AuctionPageLocators
from pages.footer_page import FooterPage
auction_element = None  # None - це означає що змінна отримає значення пізніше


# cyr_bid_text = None         Глобальна зміна визвана в конструкторі, вирішує проблему якщо, дві сторінки, і нам потрібно локатор з першої використитати на другій.
# Також була проблема, два драйвери - Інкогніто і звичайний. І воно окреом для кожного драйвера записую. Тобто якщо у нас 3 ставки, і
# два браузери, то на третю ставку воно буде брати перщий Бід


class AssertsAuction(BasePage):

    def __init__(self, driver, url=None):
        print("дочірній конструктор функцій")

        # 1. Ініціалізуємо локатори сторінки
        self.page1 = AuctionPageLocators(driver, url)
        self.page2 = FooterPage(driver, url)

        # 2. Викликаємо конструктор базового класу (BasePage, наприклад)
        super().__init__(driver, url)

        # 3. Змінна для збереження поточного значення ставки (може використовуватись в assert)
        self.cyr_bid_text = None

        # 4. Повідомлення, що можуть зʼявитись після різних типів ставок
        self.MESSAGES = {
            "success": "Your bid amount successfully saved.",
            "auto": "Your auto bid amount successfully saved",
            "fail": "You can not bid less than next minimum bid amount.",
            "fail_auto": "You can not set autobid less than next minimum bid amount."
        }

    def msg_auctions_bid(self, message_key: str) -> None:
        """Перевіряє повідомлення після дії (bid, auto-bid, помилка)."""

        MsgAppearsElement = self.driver.find_element(*self.page1.SUCCESS_MSG)
        MsgAppears = MsgAppearsElement.text

        #  Очікуване повідомлення беремо зі словника по ключу (наприклад, 'success', 'auto', 'fail')
        expected = self.MESSAGES.get(message_key)
        assert expected == MsgAppears, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')

    def success_auctions_bid(self):

        MsgAppearsElement = self.driver.find_element(*self.page1.SUCCESS_MSG)
        MsgAppears = MsgAppearsElement.text
        SuccessBidMsg = "Your bid amount successfully saved."
        assert MsgAppears == SuccessBidMsg, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')

    def success_auctions_autobid(self):
        MsgAppearsElement = self.driver.find_element(*self.page1.SUCCESS_MSG)
        MsgAppears = MsgAppearsElement.text
        SuccessBidMsg = "Your auto bid amount successfully saved"
        assert MsgAppears == SuccessBidMsg, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')

    def failed_auctions_bid(self):
        MsgAppearsElement = self.driver.find_element(*self.page1.SUCCESS_MSG)
        MsgAppears = MsgAppearsElement.text
        SuccessBidMsg = "You can not bid less than next minimum bid amount."
        assert MsgAppears == SuccessBidMsg, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')

    def assert_auctions(self) -> None:
        """
        Перевіряє, що поточна ставка (current bid) відображається коректно в обох елементах UI
        та відповідає очікуваному значенню.
        """

        # Отримуємо текст поточної ставки з першого локатора
        # Отримуємо текст і видаляємо зайві пробіли
        current_bid_1 = self.driver.find_element(*self.page1.Current_Amount)
        # Отримуємо мінімальну ставку
        current_bid_1_text = current_bid_1.text.strip()

        # Отримуємо текст поточної ставки з другого локатора
        current_bid_2 = self.driver.find_element(*self.page1.CURRENT_AMOUNT)
        current_bid_2_text = current_bid_2.text.strip()

        # Якщо глобальна змінна пусте, то перезаписуємо її значення
        # Отримуємо значення поточної ставки з третього локатора та зберігаємо його в змінну класу
        self.cyr_bid_text = self.driver.find_element(
            *self.page1.CURRENT_BID).text.strip()
        print(f"🔄 Перезаписуємо значення в класі: {self.cyr_bid_text}")

        expected_bid = self.value_for_current_assert()
        assert expected_bid == current_bid_1_text == current_bid_2_text, f"Текст '{expected_bid}' не відповідає "
        print(expected_bid, current_bid_1_text,
              current_bid_2_text, "Каррент бід відповідає ")

    #    def value_for_current(self):           #Потрібно внизу інших методів, бо вони ссилаються на цей метод
    #       curr_bid_element = self.driver.find_element(*self.CURRENT_BID2)
    #      curr_bid_text = curr_bid_element.text.strip()
    #     return curr_bid_text

    def get_min_bid_one(self, do_input=True) -> str:
        """Отримує мінімальну ставку з елемента на сторінці, очищає її та при потребі вводить у поле вводу."""
        min_bid_element = self.driver.find_element(
            # з зірочкою можна любий   By.CSS_SELECTOR - By.XPATH - By.NAME
            *self.page1.MIN_BID_LOCATOR)
        min_bid_text = min_bid_element.text

        # Очищаємо та форматуємо текст (видаляємо ₴, копійки)
        self.min_bid = str(min_bid_text.replace("₴", "").split(
            ".")[0].strip())  # форматуємо з -  ₴ 184.00  у  184
        # Вводимо мінімальну ставку в поле
        bid_input = self.driver.find_element(*self.page1.BID_INPUT_LOCATOR)
        bid_input.send_keys(self.min_bid)
        # повертає значення для методу з ассертами
        return f"₴ {self.min_bid}"

    def get_curr_bid_one(self) -> str:
        """Отримує мінімальну ставку з елемента на сторінці, очищає її та при потребі вводить у поле вводу."""

        # з зірочкою можна любий   By.CSS_SELECTOR - By.XPATH - By.NAME
        min_bid_element = self.driver.find_element(*self.page1.CURRENT_BID)
        curr_bid_text = min_bid_element.text

        # Очищаємо та форматуємо текст (видаляємо ₴, копійки)
        self.curr_bid = str(curr_bid_text.replace(
            "₴", "").split(".")[0].strip())

        return f"₴ {self.curr_bid}"

    def assert_auctions_my_acount_bid(self) -> None:
        """
            Перевіряє, що поточна ставка відображається правильно в розділі 'My Account'.
            """
        my_account_bid_1 = self.driver.find_element(
            *self.page1.MY_ACCOUNT_AUCTION_BID)
        my_account_bid_1_text = my_account_bid_1.text.strip()

        # Очікуване значення зберігається у класі або отримується динамічно
        expected_bid = self.value_for_current_assert()

        # Перевіряємо відповідність значень
        assert expected_bid == my_account_bid_1_text, f"Текст '{expected_bid}' не відповідає "
        print(my_account_bid_1_text, "Каррент бід відповідає ")

    def assert_auctions_seller_dashboard_bid(self) -> None:
        """
            Перевіряє, що поточна ставка відображається правильно в Seller Dashboard.
            """
        seller_dashboard_bid = self.driver.find_element(
            *self.page1.SELLER_DASHBOARD_AUCTION_BID)
        seller_dashboard_bid_text = seller_dashboard_bid.text.strip()

        # Отримуємо очікуване значення (наприклад, через логіку попередньої ставки)
        expected_bid = self.value_for_current_assert()

        # Перевіряємо відповідність значень
        assert expected_bid == seller_dashboard_bid_text, f"Текст '{expected_bid}' не відповідає {seller_dashboard_bid_text}"
        print(seller_dashboard_bid_text, "Каррент бід відповідає ")

    def auction_name(self) -> str:
        """
            Повертає назву аукціону зі сторінки. Назва зберігається глобально,
            щоб уникнути повторного зчитування на наступних сторінках.
            """

        # Отримуємо назву аукціону один раз і зберігаємо її в глобальній змінній. Вона також є зверху сторінки
        global auction_element
        # Якщо назва ще не була збережена — зчитуємо її зі сторінки
        # Без неї буде повторно шукати назву з першої сторінки аукціону , на другій. Витратив багато часу на це
        if auction_element is None:
            auction_element = self.driver.find_element(
                By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[1]/h1/span").text.strip()
        print(f"🔎 назва продукту: {auction_element}")
        return auction_element

    def get_product_text_from_modal(self) -> tuple[str, str]:
        """
            Парсить HTML з iframe модального вікна та повертає назву продукту і його ціну.
            """
        # Знаходимо iframe у модальному вікні
        iframe = self.driver.find_element(
            By.XPATH, "//aside[contains(@class, '_show')]//iframe")
        srcdoc_html = iframe.get_attribute("srcdoc")

        # Парсимо HTML за допомогою BeautifulSoup
        soup = BeautifulSoup(srcdoc_html, "html.parser")

        # Очищуємо попередні значення
        self.product_notification = ""
        self.product_price = ""

        try:
            # 1. Шукаємо назву товару по точному тексту
            name_element = soup.find("a", string=auction_element)
            if name_element:
                self.product_notification = name_element.text.strip()
                print(f"📦 Назва знайдена: {self.product_notification}")

                # 2. Шукаємо ціну по точному тексту (наприклад, $499.00)
                label = soup.find("td", string="Your Bid") or soup.find(
                    "td", string="Your Auto Bid")
                self.product_price = label.find_next(
                    "td").find_next("td").text.strip()
                print(f"💰 Ціна знайдена: {self.product_price}")

        except Exception as e:
            print("❌ Помилка при обробці модалки:", e)

        return self.product_price, self.product_notification

        # якщо без селф то не зможемо її використувативи в інших функціях

    def auction_notification(self, mode: str) -> None:
        """
            Перевіряє повідомлення про аукціон у модальному вікні відповідно до очікуваної ставки.

            """
        # ⬅️ зберігаємо self.min_bid один раз
        expected_name = self.auction_name()
        # expected_price = f"₴ {self.min_bid}.00"

        # Автоматично визначаємо expected_price
        if mode == "curr":
            # self.get_min_bid_one(do_input=False)
            expected_price = f"₴ {self.curr_bid}.00"
        elif mode == "min":

            expected_price = f"₴ {self.min_bid}.00"
        else:
            raise ValueError("❌ Використай режим 'min' або 'curr'")

        # 🔍 Шукаємо всі елементи нотифікацій у таблиці
        notification_elements = self.driver.find_elements(
            By.XPATH, "/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr/td[10]")
        for i, element in enumerate(notification_elements, start=1):
            element.click()
            time.sleep(3)
            self.driver.find_element(
                By.XPATH,
                f"/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[{i}]/td[10]/div/ul/li[1]").click()
            # Text_Product = self.driver.find_element(By.XPATH, '//td/a[contains(text(), "Laptop HP ProBook 440 G7")]').text
            # print(Text_Product)
            time.sleep(3)

            # 📦 Отримуємо назву і ціну з модального вікна
            product_price, product_name = self.get_product_text_from_modal()

            try:
                # 🔹 викликаємо метод, щоб оновити self.product_notification
                self.get_product_text_from_modal()

                if product_name == expected_name:
                    assert product_price == expected_price, "ціна не співпадає"
                    print(f"✅ Збіг: {product_price} == {expected_price}")
                    break
                else:
                    print("🔁 Не збіглось, шукаємо далі.")
                    self.driver.find_element(By.CSS_SELECTOR,
                                             "#html-body > div.modals-wrapper > aside.modal-slide.mpsmtp-modal-email._inner-scroll._show > div.modal-inner-wrap > header > button").click()
            except Exception as e:
                print("❌ Помилка при обробці модалки:", e)
                self.driver.find_element(
                    By.CSS_SELECTOR,
                    "#html-body > div.modals-wrapper > aside.modal-slide.mpsmtp-modal-email._inner-scroll._show > div.modal-inner-wrap > header > button").click()
                continue

    def auction_bid_my_account(self) -> None:
        """
            Перевіряє, що ставка продукту в таблиці 'My Account' відповідає очікуваній.

            Порівнює назву товару з таблиці зі збереженим значенням, знаходить відповідний рядок і перевіряє значення ставки.
            Використовується після розміщення ставки на аукціон.

            Raises:
                AssertionError: якщо значення ставки не збігається з очікуваним.
            """

        # 📌 Отримуємо назву аукціону з попередньо збереженої глобальної змінної або зчитуємо з UI
        auction_name_text2 = self.auction_name()  # ссилка на фунцію auction_name
        # Лог для дебагу
        print(f"🎯 Шукаємо продукт у таблиці: '{auction_name_text2}'")
        # Шукаємо рядок, де є назва продукту, і отримуємо текст
        #        product_name = "Laptop HP ProBook 440 G7 [63599]"
        row = self.driver.find_element(
            By.XPATH,
            f"//td[@data-th='Product Name ']/a/span[text()='{auction_name_text2}']/parent::a/parent::td/parent::tr")

        # 💬 Отримуємо значення ставки з другого стовпця відповідного рядка
        bid_value = row.find_element(By.XPATH, "./td[2]").text.strip()
        print(
            f"🔎 Знайдено продукт: {auction_name_text2} | Його ставка: {bid_value}")

        # Перевіряємо через assert
        expected_bid = self.value_for_current_assert()  # "₴ 33,780.00"
        assert bid_value == expected_bid, f"❌ Очікувана ціна {expected_bid}, але знайдено {bid_value}"
        print(
            f"✅ Перевірка пройшла успішно! {auction_name_text2}: {expected_bid}")

    @staticmethod
    def auction_edit_click_seller_dashboard(self) -> tuple[By, str]:
        """
            Генерує локатор для кнопки 'EDIT' на сторінці Seller Dashboard
            для певного товару (назва задається у змінній `auction_edit_text`).

            Returns:
                tuple[By, str]: локатор типу (By.XPATH, шлях до кнопки EDIT)
            """
        auction_edit_text = "Laptop HP ProBook 440 G7 [63474]"
        # Шлях до рядка з цією назвою
        row_xpath = f"//div[@class='data-grid-cell-content' and text()='{auction_edit_text}']/ancestor::tr"
        # Шлях до кнопки "edit" у тому ж рядку 21-та колонка
        edit_button_xpath = f"{row_xpath}/td[21]/a"
        return (By.XPATH, edit_button_xpath)

    def auction_buy_now_assert(self, status_text):
        # Знаходимо рядок по назві продукту
        auction_text = "Laptop HP ProBook 440 G7 [63494]"
        row_xpath = f"//div[@class='data-grid-cell-content' and text()='{auction_text}']/ancestor::tr"
        # Шукаємо в цьому ж рядку комірку, яка містить текст статусу
        status_xpath = f"{row_xpath}//td[contains(., '{status_text}')]"
        # Знаходимо елемент і отримуємо текст
        status_element = self.driver.find_element(By.XPATH, status_xpath)
        actual_status = status_element.text.strip()

        # Перевірка
        assert actual_status == status_text, f"❌ Очікував 'Auction Time End', отримав '{actual_status}'"

        return status_element

    # Потрібно внизу інших методів, бо вони ссилаються на цей метод

    def value_for_current_assert(self) -> str:
        """
            Повертає поточну ставку (current bid), яка була збережена раніше або зчитується вперше.

            Якщо значення `self.cyr_bid_text` ще не збережене, витягує його зі сторінки по локатору `CURRENT_BID`,
            і зберігає для подальшого використання (наприклад, на інших сторінках, де цього елемента немає).

            """

        # глобальна зміна потрібна , бо локатор Карент Бід на сторінці Аукціону, а ми перевіряємо ще на інших сторінках, і воно не бачить локатор Карент Бід з першої сторінки Аукціону
        if self.cyr_bid_text is None:  # саме така конструкція, щоб працювало з глобальною змінною - для перевірки
            # Отримуємо значення ставки лише один раз — якщо ще не збережене
            self.cyr_bid_text = self.driver.find_element(
                *self.page1.CURRENT_BID).text.strip()
            print(f"✅ Використовуємо збережене значення: {self.cyr_bid_text}")
        return self.cyr_bid_text

    def rt(self):
        # Знаходимо колонку "Product Name" та шукаємо в ній потрібний продукт
        product_xpath = f"//td[contains(text(), '{auction_name_text}') and @class='product-name-column']"
        product_element = self.driver.find_element(By.XPATH, product_xpath)

        # Отримуємо значення "Your bid" у цьому ж рядку
        # Наступний <td> після "Product Name"
        bid_xpath = f"{product_xpath}/following-sibling::td[1]"
        bid_text = self.driver.find_element(By.XPATH, bid_xpath).text.strip()

        print(
            f"🔎 Знайдено продукт: {auction_name_text} | Його ставка: {bid_text}")

        # Очікуване значення для перевірки
        expected_bid = "₴ 198.00"
        assert bid_text == expected_bid, f"❌ Очікувана ціна {expected_bid}, але знайдено {bid_text}"
        print(
            f"✅ Перевірка пройшла успішно! {auction_name_text}: {expected_bid}")

#        Current_Bid = self.driver.find_element(*self.page1.NextMinimumBid)
#        assert "₴ 576" in Current_Bid.text, f"Текст '{Current_Bid.text}' не відповідає"
#        print("Карент бід відповідає")

#       Current_Amount = self.driver.find_element(*self.page1.NextMinimumBid)
#       assert "576" in Current_Amount.text, f"Текст '{Current_Amount.text}' не відповідає"
#       print("Карент Амоунт бід відповідає")

#       Bid_Amount = self.driver.find_element(*self.page1.NextMinimumBid)
#       assert "576" in Bid_Amount.text, f"Текст '{Bid_Amount.text}' не відповідає"
#      print("Бід Амоунт бід відповідає")
