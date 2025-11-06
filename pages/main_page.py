from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    def click_login_register(self):
        self.click(MainPageLocators.LOGIN_REGISTER_BUTTON)
    
    def click_create_ad(self):
        self.click(MainPageLocators.CREATE_AD_BUTTON)
    
    def click_logout(self):
        self.click(MainPageLocators.LOGOUT_BUTTON)
    
    def is_user_avatar_displayed(self):
        """Аватара нет, но есть имя пользователя - используем его как индикатор"""
        return self.is_user_name_displayed()
    
    def is_user_name_displayed(self):
        return self.is_displayed(MainPageLocators.USER_NAME)
    
    def get_user_name(self):
        return self.get_text(MainPageLocators.USER_NAME)
    
    def is_auth_modal_displayed(self):
        return self.is_displayed(MainPageLocators.AUTH_MODAL_TITLE)
    
    def is_login_register_button_displayed(self):
        return self.is_displayed(MainPageLocators.LOGIN_REGISTER_BUTTON_UNAUTHORIZED)
    
    def is_user_logged_in(self):
        """Проверка что пользователь авторизован"""
        return self.is_user_name_displayed() and self.is_displayed(MainPageLocators.LOGOUT_BUTTON)