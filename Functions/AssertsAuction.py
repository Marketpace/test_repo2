import time
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from Base.BasePage import BasePage
from Pages.HomePageLocators import HomePageLocators
from Pages.AuctionPageLocators import AuctionPageLocators
from selenium.webdriver.chrome.options import Options
from selenium import webdriver




auction_element = None        # None - це означає що змінна отримає значення пізніше
#cyr_bid_text = None         Глобальна зміна визвана в конструкторі, вирішує проблему якщо, дві сторінки, і нам потрібно локатор з першої використитати на другій.
                             #Також була проблема, два драйвери - Інкогніто і звичайний. І воно окреом для кожного драйвера записую. Тобто якщо у нас 3 ставки, і
                             # два браузери, то на третю ставку воно буде брати перщий Бід



class AssertsAuction(BasePage):


    # Локатори
    MIN_BID_LOCATOR = (By.XPATH,'/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[3]/span')  # показується як ₴ 184.00
    # maincontent > div.columns > div > div.product-info-main > div.wk_product_background.wk-buy-it-now > div > div > div.form-add.auction-detail-section > div.wk_wrap > div > div.wk_row.next-min-bid > span
    CURRENT_BID = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[4]/div/div/div[2]/div[2]/div/div[2]/span")
    CURRENT_AMOUNT = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[4]/div/div[6]/div/div[1]/table/tbody/tr[1]/td[3]")
    BID_INPUT_LOCATOR = (By.CSS_SELECTOR, '#bidding_amount')  # Поле введення ставки
    SUBMIT_BID_LOCATOR = (By.CSS_SELECTOR, "#submit_bid")  # Кнопка підтвердження
    My_Account_Auction_Bid = (By.XPATH, "/html/body/div[3]/main/div[2]/div[1]/div[3]/table/tbody/tr[2]/td[2]")  #змінюється у 6737 порядок
    My_Account_Auction_Bid_Details = (By.XPATH, "/html/body/div[3]/main/div[2]/div[2]/div/div[2]/ul/li[6]")
    SELLER_DASHBOARD_AUCTION_BID = (By.XPATH, "/html/body/div[4]/main/div[2]/div/div[2]/div[3]/table/tbody/tr[1]/td[3]/div")
    Auction_Name = (By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[1]/h1/span")



    def __init__(self, driver, url=None):
        print("дочірній конструктор функцій")
        self.page1 = AuctionPageLocators(driver, url)
        super().__init__(driver, url)  # Ініціалізація базового класу

        self.cyr_bid_text = None  # 🔹 Оголошуємо змінну в класі


    def success_auctions_bid (self):

        MsgAppearsElement = self.driver.find_element(*self.page1.SuccessMsg)
        MsgAppears = MsgAppearsElement.text
        SuccessBidMsg = "Your bid amount successfully saved."
        assert MsgAppears == SuccessBidMsg, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')

    def success_auctions_autobid (self):
        MsgAppearsElement = self.driver.find_element(*self.page1.SuccessMsg)
        MsgAppears = MsgAppearsElement.text
        SuccessBidMsg = "Your auto bid amount successfully saved"
        assert MsgAppears == SuccessBidMsg, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')


    def failed_auctions_bid (self):
        MsgAppearsElement = self.driver.find_element(*self.page1.SuccessMsg)
        MsgAppears = MsgAppearsElement.text
        SuccessBidMsg = "You can not bid less than next minimum bid amount."
        assert MsgAppears == SuccessBidMsg, "Повідовлення НЕПРАВИЛЬНЕ"
        print('Повідомлення ВІРНЕ')


    def assert_auctions(self):

        current_bid_1 = self.driver.find_element(*self.page1.Current_Amount)                                       # Отримуємо текст і видаляємо зайві пробіли
        current_bid_1_text = current_bid_1.text.strip()                                                          # Отримуємо мінімальну ставку
        current_bid_2 = self.driver.find_element(*self.CURRENT_AMOUNT)
        current_bid_2_text = current_bid_2.text.strip()

        # Якщо глобальна змінна пусте, то перезаписуємо її значення
        self.cyr_bid_text = self.driver.find_element(*self.CURRENT_BID).text.strip()
        print(f"🔄 Перезаписуємо значення в класі: {self.cyr_bid_text}")

        expected_bid = self.value_for_current_assert()
        assert expected_bid == current_bid_1_text == current_bid_2_text, f"Текст '{expected_bid}' не відповідає "
        print(expected_bid, current_bid_1_text, current_bid_2_text, "Каррент бід відповідає ")


#    def value_for_current(self):           #Потрібно внизу інших методів, бо вони ссилаються на цей метод
 #       curr_bid_element = self.driver.find_element(*self.CURRENT_BID2)
  #      curr_bid_text = curr_bid_element.text.strip()
   #     return curr_bid_text



    def get_min_bid_one(self):
        min_bid_element = self.driver.find_element(*self.MIN_BID_LOCATOR)  # з зірочкою можна любий   By.CSS_SELECTOR - By.XPATH - By.NAME
        min_bid_text = min_bid_element.text
        self.min_bid = str(min_bid_text.replace("₴", "").split(".")[0].strip())  # форматуємо з -  ₴ 184.00  у  184
        bid_input = self.driver.find_element(*self.BID_INPUT_LOCATOR)     # Вводимо мінімальну ставку в поле
        bid_input.send_keys(self.min_bid)
        return f"₴ {self.min_bid}"                                             # повертає значення для методу з ассертами


    def get_curr_bid_one(self):
        min_bid_element = self.driver.find_element(*self.Current_BID_LOCATOR)  # з зірочкою можна любий   By.CSS_SELECTOR - By.XPATH - By.NAME
        curr_bid_text = min_bid_element.text
        self.curr_bid = str(curr_bid_text.replace("₴", "").split(".")[0].strip())
        bid_input = self.driver.find_element(*self.BID_INPUT_LOCATOR)
        bid_input.send_keys(self.curr_bid)
        return f"₴ {self.curr_bid}"



    def assert_auctions_my_acount_bid(self):
        my_account_bid_1 = self.driver.find_element(*self.My_Account_Auction_Bid)
        my_account_bid_1_text = my_account_bid_1.text.strip()
        expected_bid = self.value_for_current_assert()
        assert expected_bid == my_account_bid_1_text , f"Текст '{expected_bid}' не відповідає "
        print(my_account_bid_1_text, "Каррент бід відповідає ")

    def assert_auctions_seller_dashboard_bid(self):
        seller_dashboard_bid = self.driver.find_element(*self.SELLER_DASHBOARD_AUCTION_BID)
        seller_dashboard_bid_text = seller_dashboard_bid.text.strip()
        expected_bid = self.value_for_current_assert()
        assert expected_bid == seller_dashboard_bid_text , f"Текст '{expected_bid}' не відповідає "
        print(seller_dashboard_bid_text, "Каррент бід відповідає ")

    def auction_name(self):

        global auction_element                                          # Отримуємо назву аукціону один раз і зберігаємо її в глобальній змінній. Вона також є зверху сторінки
        if auction_element is None:                                     # Без неї буде повторно шукати назву з першої сторінки аукціону , на другій. Витратив багато часу на це
            auction_element = self.driver.find_element(By.XPATH, "/html/body/div[3]/main/div[2]/div/div[3]/div[1]/h1/span").text.strip()
        print(f"🔎 назва продукту: {auction_element}")
        return auction_element




    def get_product_text_from_modal(self) -> tuple[str, str]:
        iframe = self.driver.find_element(By.XPATH, "//aside[contains(@class, '_show')]//iframe")
        srcdoc_html = iframe.get_attribute("srcdoc")
        soup = BeautifulSoup(srcdoc_html, "html.parser")

        self.product_notification = ""
        self.product_price = ""

        try:
            # 1. Шукаємо назву товару по точному тексту
            name_element = soup.find("a", string=auction_element)
            if name_element:
                self.product_notification = name_element.text.strip()
                print(f"📦 Назва знайдена: {self.product_notification}")

            # 2. Шукаємо ціну по точному тексту (наприклад, $499.00)
                label = soup.find("td", string="Your Bid") or soup.find("td", string="Your Auto Bid")
                self.product_price = label.find_next("td").find_next("td").text.strip()
                print(f"💰 Ціна знайдена: {self.product_price}")

        except Exception as e:
            print("❌ Помилка при обробці модалки:", e)

        return self.product_price, self.product_notification

          # якщо без селф то не зможемо її використувативи в інших функціях






    def auction_notification(self):
          # ⬅️ зберігаємо self.min_bid один раз
        expected_name = self.auction_name()
        expected_price = f"₴ {self.min_bid}.00"

        notification_elements = self.driver.find_elements(By.XPATH,"/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr/td[10]")
        for i, element in enumerate(notification_elements, start=1):
            element.click()
            time.sleep(3)
            self.driver.find_element(By.XPATH,f"/html/body/div[2]/main/div[2]/div/div/div/div[4]/table/tbody/tr[{i}]/td[10]/div/ul/li[1]").click()
            #Text_Product = self.driver.find_element(By.XPATH, '//td/a[contains(text(), "Laptop HP ProBook 440 G7")]').text
            #print(Text_Product)
            time.sleep(3)
            product_price, product_name = self.get_product_text_from_modal()

            try:
                self.get_product_text_from_modal()  # 🔹 викликаємо метод, щоб оновити self.product_notification

                if product_name == expected_name:
                    assert product_price == expected_price,"ціна не співпадає"
                    print(f"✅ Збіг: {product_price} == {expected_price}")
                    break
                else:
                    print("🔁 Не збіглось, шукаємо далі.")
                    self.driver.find_element(By.CSS_SELECTOR,
                                             "#html-body > div.modals-wrapper > aside.modal-slide.mpsmtp-modal-email._inner-scroll._show > div.modal-inner-wrap > header > button").click()
            except Exception as e:
                print("❌ Помилка при обробці модалки:", e)
                self.driver.find_element(By.CSS_SELECTOR, "#html-body > div.modals-wrapper > aside.modal-slide.mpsmtp-modal-email._inner-scroll._show > div.modal-inner-wrap > header > button").click()
                continue









    def auction_bid_my_account(self):

        auction_name_text2 = self.auction_name()                         #ссилка на фунцію auction_name
        print(f"🎯 Шукаємо продукт у таблиці: '{auction_name_text2}'")   # Лог для дебагу
        # Шукаємо рядок, де є назва продукту, і отримуємо текст
#        product_name = "Laptop HP ProBook 440 G7 [63599]"
        row = self.driver.find_element(By.XPATH,f"//td[@data-th='Product Name ']/a/span[text()='{auction_name_text2}']/parent::a/parent::td/parent::tr")
        bid_value = row.find_element(By.XPATH, "./td[2]").text.strip()
        print(f"🔎 Знайдено продукт: {auction_name_text2} | Його ставка: {bid_value}")



        # Перевіряємо через assert
        expected_bid = self.value_for_current_assert()                                                                                     #"₴ 33,780.00"
        assert bid_value == expected_bid, f"❌ Очікувана ціна {expected_bid}, але знайдено {bid_value}"
        print(f"✅ Перевірка пройшла успішно! {auction_name_text2}: {expected_bid}")

    @staticmethod
    def auction_edit_click_seller_dashboard(self):
        auction_edit_text = "Laptop HP ProBook 440 G7 [63494]"

        row_xpath = f"//div[@class='data-grid-cell-content' and text()='{auction_edit_text}']/ancestor::tr"
        # Шлях до кнопки "edit" у тому ж рядку
        edit_button_xpath = f"{row_xpath}/td[21]/a"
        return (By.XPATH, edit_button_xpath)




    def value_for_current_assert(self):               #Потрібно внизу інших методів, бо вони ссилаються на цей метод
                                   # глобальна зміна потрібна , бо локатор Карент Бід на сторінці Аукціону, а ми перевіряємо ще на інших сторінках, і воно не бачить локатор Карент Бід з першої сторінки Аукціону
        if self.cyr_bid_text is None:                  #саме така конструкція, щоб працювало з глобальною змінною - для перевірки
            self.cyr_bid_text = self.driver.find_element(*self.CURRENT_BID).text.strip()
            print(f"✅ Використовуємо збережене значення: {self.cyr_bid_text}")
        return self.cyr_bid_text








    def rt(self):
        # Знаходимо колонку "Product Name" та шукаємо в ній потрібний продукт
        product_xpath = f"//td[contains(text(), '{auction_name_text}') and @class='product-name-column']"
        product_element = self.driver.find_element(By.XPATH, product_xpath)

        # Отримуємо значення "Your bid" у цьому ж рядку
        bid_xpath = f"{product_xpath}/following-sibling::td[1]"  # Наступний <td> після "Product Name"
        bid_text = self.driver.find_element(By.XPATH, bid_xpath).text.strip()

        print(f"🔎 Знайдено продукт: {auction_name_text} | Його ставка: {bid_text}")

        # Очікуване значення для перевірки
        expected_bid = "₴ 198.00"
        assert bid_text == expected_bid, f"❌ Очікувана ціна {expected_bid}, але знайдено {bid_text}"
        print(f"✅ Перевірка пройшла успішно! {auction_name_text}: {expected_bid}")



#        Current_Bid = self.driver.find_element(*self.page1.NextMinimumBid)
#        assert "₴ 576" in Current_Bid.text, f"Текст '{Current_Bid.text}' не відповідає"
#        print("Карент бід відповідає")

#       Current_Amount = self.driver.find_element(*self.page1.NextMinimumBid)
#       assert "576" in Current_Amount.text, f"Текст '{Current_Amount.text}' не відповідає"
#       print("Карент Амоунт бід відповідає")

#       Bid_Amount = self.driver.find_element(*self.page1.NextMinimumBid)
#       assert "576" in Bid_Amount.text, f"Текст '{Bid_Amount.text}' не відповідає"
#      print("Бід Амоунт бід відповідає")

