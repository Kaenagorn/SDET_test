
class BasePage():
    def __init__(self, browser):
        self.browser = browser
        self.url = "https://practice-automation.com/form-fields/"
    
    def open(self):
        self.browser.get(self.url)
        
    def scroll_to(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)