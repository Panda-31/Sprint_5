import pytest
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from locators.main_page_locators import MainPageLocators

class TestLogout:
    def test_successful_logout(self, driver, wait, generate_email, generate_password):
        main_page = MainPage(driver, wait)
        registration_page = RegistrationPage(driver, wait)

        main_page.click_login_register()
        registration_page.register_user(generate_email, generate_password)

        assert main_page.is_user_name_displayed()

        main_page.click_logout()
        
        assert main_page.is_login_register_button_displayed()
        assert not main_page.is_user_name_displayed()