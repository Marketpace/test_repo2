import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.footer_page import FooterPage



def test_contact_us(chrome_driver):

    contact_us = FooterPage(chrome_driver, "https://store-stage2.softserveinc.com")
    contact_us.open()
    time.sleep(3)

    contact_us.assert_footer(contact_us.CONTACT_US,  "https://store-stage2.softserveinc.com/en_UA/contact/")