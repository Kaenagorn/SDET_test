from selenium.webdriver.common.by import By

class MainPageLocators():
    NAME_FIELD = (By.CSS_SELECTOR, "[name=name-input]")
    PASSWORD_FIELD = (By.XPATH, '//input[contains(@type, "password")]')
    CHECK_MILK = (By.CSS_SELECTOR, "[value='Milk']")
    CHECK_COFFEE = (By.CSS_SELECTOR, "[value='Coffee']")
    CHECK_YELLOW = (By.CSS_SELECTOR, "[value='Yellow']")
    DROPDOWN_LIST = (By.ID, "automation")
    DROPDOW_YES = (By.CSS_SELECTOR, "[value='yes']")
    EMAIL_FIELD = (By.ID, "email")
    AUTOMATION_TOOLS_LIST = (By.XPATH, '//*[@id="feedbackForm"]/ul')
    MESSAGE_FIELD = (By.ID, "message")
    SUBMIT_BUTTON = (By.ID, "submit-btn")