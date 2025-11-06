import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from locators.main_page_locators import MainPageLocators

class TestLogin:
    def test_successful_login(self, driver, wait, generate_email, generate_password):
        main_page = MainPage(driver, wait)
        login_page = LoginPage(driver, wait)
        registration_page = RegistrationPage(driver, wait)
        
        main_page.click_login_register()
        registration_page.register_user(generate_email, generate_password)

        assert main_page.is_user_name_displayed()

        main_page.click_logout()

        wait.until(lambda driver: main_page.is_login_register_button_displayed())

        main_page.click_login_register()
        login_page.login_user(generate_email, generate_password)

        assert main_page.is_user_name_displayed()
        assert main_page.get_user_name() == "User."