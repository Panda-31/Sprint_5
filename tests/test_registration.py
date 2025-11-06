import pytest
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from locators.main_page_locators import MainPageLocators

class TestRegistration:
    def test_successful_registration(self, driver, wait, generate_email, generate_password):
        main_page = MainPage(driver, wait)
        registration_page = RegistrationPage(driver, wait)

        main_page.click_login_register()

        registration_page.register_user(generate_email, generate_password)

        assert main_page.is_user_name_displayed(), "Имя пользователя не отображается"
        assert main_page.get_user_name() == "User.", f"Ожидалось 'User.', но получено '{main_page.get_user_name()}'"
        assert main_page.is_displayed(MainPageLocators.LOGOUT_BUTTON), "Кнопка выхода не отображается"
        
        print(f"Регистрация успешна! Пользователь: {main_page.get_user_name()}")

    def test_registration_invalid_email(self, driver, wait):
        main_page = MainPage(driver, wait)
        registration_page = RegistrationPage(driver, wait)

        main_page.click_login_register()

        registration_page.click_no_account()

        registration_page.enter_email("invalid-email")
        registration_page.click_create_account()

        driver.implicitly_wait(2)

        assert registration_page.is_error_field_displayed() or registration_page.is_error_message_displayed()

    def test_registration_existing_user(self, driver, wait, generate_email, generate_password):
        main_page = MainPage(driver, wait)
        registration_page = RegistrationPage(driver, wait)

        main_page.click_login_register()
        registration_page.register_user(generate_email, generate_password)

        assert main_page.is_user_name_displayed()

        main_page.click_logout()

        wait.until(lambda driver: main_page.is_login_register_button_displayed())

        main_page.click_login_register()
        registration_page.register_user(generate_email, generate_password)

        assert registration_page.is_error_field_displayed() or registration_page.is_error_message_displayed()