from pages.main_page import MainPage

def test_automation(browser):
    automation_page = MainPage(browser)
    automation_page.open()
    automation_page.fill_name("Kirill")
    automation_page.fill_password("password")
    automation_page.check_drinks()
    automation_page.check_color()
    automation_page.dropdown_yes()
    automation_page.fill_email("email@mail.com")