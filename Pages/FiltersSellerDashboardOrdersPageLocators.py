from selenium.webdriver.common.by import By
from Base.BasePage import BasePage
from datetime import datetime


class FiltersSellerDashboardOrdersPageLocators(BasePage):


    Purchased_On_from =(By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/fieldset[2]/div[1]/div/input")
    Purchased_On_to =(By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/fieldset[2]/div[2]/div/input")
    statusClosed = (By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[2]/div/div[2]/ul/li[2]/div")
    statusDone = (By.CSS_SELECTOR, "#ROCC4C3 > div.action-menu._active > div > button:nth-child(2)")
    Approval_Status = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[3]/div")
    Customer_Group = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[14]/div")
    Payment_Method = (By.XPATH,"/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[13]/div")
    status =(By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/fieldset/div[2]/div")
    today = (By.CSS_SELECTOR,"#ui-datepicker-div > table > tbody > tr:nth-child(1) > td.ui-datepicker-week-end.ui-datepicker-days-cell-over.ui-datepicker-today")
    Apply_Filters = (By.XPATH, "/html/body/div[4]/main/div[2]/div/div/div[2]/div[1]/div[5]/div/div/button[2]")

    def select_date(self, target_date: datetime):
        """
        Вибирає дату в календарі. Передай дату у форматі datetime.
        """
        day = target_date.day
        month = target_date.month - 1  # UI Datepicker: місяці з 0
        year = target_date.year

        xpath = (
            f"//td[@data-handler='selectDay' and @data-month='{month}' "
            f"and @data-year='{year}']/a[@data-date='{day}']"
        )

        self.driver.find_element(By.XPATH, xpath).click()






