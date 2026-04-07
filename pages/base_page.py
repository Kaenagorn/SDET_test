from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class BasePage():
    def __init__(self, browser):
        self.browser = browser
        self.url = "https://practice-automation.com/form-fields/"
        self.wait = WebDriverWait(browser, 10)
    
    def open(self):
        self.browser.get(self.url)
        
    def safe_click_element(self, element):
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", element)
        time.sleep(0.3)
        self.wait.until(EC.element_to_be_clickable(element))
        element.click()
        
    def get_alert_text(self, timeout=10):
        alert = WebDriverWait(self.browser, timeout).until(EC.alert_is_present())
        return alert.text
    
    def accept_alert(self, timeout=10):
        alert = WebDriverWait(self.browser, timeout).until(EC.alert_is_present())
        alert.accept()
    
    def get_and_accept_alert(self, timeout=10):
        alert = WebDriverWait(self.browser, timeout).until(EC.alert_is_present())
        text = alert.text
        alert.accept()
        return text