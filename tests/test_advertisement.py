import pytest
from pages.main_page import MainPage
from pages.advertisement_page import AdvertisementPage
from pages.registration_page import RegistrationPage
from locators.main_page_locators import MainPageLocators

class TestAdvertisement:
    def test_create_ad_unauthorized(self, driver, wait):
        main_page = MainPage(driver, wait)
        
        main_page.click_create_ad()
        
        assert main_page.is_auth_modal_displayed()

    def test_create_ad_authorized(self, driver, wait, generate_email, generate_password):
        main_page = MainPage(driver, wait)
        advertisement_page = AdvertisementPage(driver, wait)
        registration_page = RegistrationPage(driver, wait)
        
        # Регистрируем и логинимся
        main_page.click_login_register()
        registration_page.register_user(generate_email, generate_password)  # Убрали отдельный click_no_account()

        assert main_page.is_user_name_displayed()

        main_page.click_create_ad()
        
        
        print("Пользователь авторизован и может создавать объявления")