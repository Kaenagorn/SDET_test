from .base_page import BasePage
from .locators import MainPageLocators
from selenium.webdriver.common.by import By
import time


class MainPage(BasePage): 
    def fill_name(self, test_name):
        input_name = self.browser.find_element(*MainPageLocators.NAME_FIELD)
        input_name.send_keys(test_name)
        
    def fill_password(self, test_pass):
        input_pass = self.browser.find_element(*MainPageLocators.PASSWORD_FIELD)
        input_pass.send_keys(test_pass)
        
    def check_drinks(self):
        milk_check = self.browser.find_element(*MainPageLocators.CHECK_MILK)
        milk_check.click()
        coffee_check = self.browser.find_element(*MainPageLocators.CHECK_COFFEE)
        coffee_check.click()
        
    def check_color(self):
        yellow_check = self.browser.find_element(*MainPageLocators.CHECK_YELLOW)
        self.browser.execute_script("arguments[0].scrollIntoView(true);", yellow_check)
        time.sleep(0.3)
        yellow_check.click()
        
    def dropdown_yes(self):
        find_dropdown = self.browser.find_element(*MainPageLocators.DROPDOWN_LIST)
        self.browser.execute_script("arguments[0].scrollIntoView(true);", find_dropdown)
        time.sleep(0.3)
        find_dropdown.click()
        find_yes = self.browser.find_element(*MainPageLocators.DROPDOW_YES)
        find_yes.click()