from .base_page import BasePage
from .locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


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
        self.safe_click_element(yellow_check)
        
    def dropdown_yes(self):
        find_dropdown = self.browser.find_element(*MainPageLocators.DROPDOWN_LIST)
        self.safe_click_element(find_dropdown)
        find_yes = self.browser.find_element(*MainPageLocators.DROPDOW_YES)
        self.safe_click_element(find_yes)
        
    def fill_email(self, test_email):
        input_email = self.browser.find_element(*MainPageLocators.EMAIL_FIELD)
        input_email.send_keys(test_email)
        
    def automation_tools(self):
        tools_elements = self.browser.find_elements(*MainPageLocators.AUTOMATION_TOOLS_LIST)
        tools = [element.text.strip() for element in tools_elements]
        tools_count = len(tools)
        
        longest_tool = max(tools, key=len)
        longest_tool_length = len(longest_tool)
        
        message = f"Количество инструментов: {tools_count}. Самый длинный: {longest_tool}" 
        message_field = self.browser.find_element(*MainPageLocators.MESSAGE_FIELD)
        message_field.send_keys(message)
        
    def push_submit(self):
        submit_button = self.browser.find_element(*MainPageLocators.SUBMIT_BUTTON)
        self.safe_click_element(submit_button)
        
    def check_alert(self):
        alert = WebDriverWait(self.browser, 10).until(EC.alert_is_present())
        assert alert.text == "Message received!", f"Ожидалось 'Message received!', получено '{alert_text}'"
        alert.accept()