from pages.base_page import BasePage
from locators.registration_locators import RegistrationLocators

class RegistrationPage(BasePage):
    def click_no_account(self):
        """Клик на кнопку 'Нет аккаунта' в форме авторизации"""
        self.click(RegistrationLocators.NO_ACCOUNT_BUTTON)
    
    def click_create_account(self):
        """Клик на кнопку 'Создать аккаунт' в форме регистрации"""
        self.click(RegistrationLocators.CREATE_ACCOUNT_BUTTON)
    
    def enter_email(self, email):
        """Ввод email в форме регистрации"""
        self.send_keys(RegistrationLocators.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Ввод пароля в форме регистрации"""
        self.send_keys(RegistrationLocators.PASSWORD_INPUT, password)
    
    def enter_confirm_password(self, password):
        """Ввод подтверждения пароля в форме регистрации"""
        self.send_keys(RegistrationLocators.CONFIRM_PASSWORD_INPUT, password)
    
    def is_error_field_displayed(self):
        """Проверка наличия ошибки в поле"""
        return self.is_displayed(RegistrationLocators.ERROR_FIELD)
    
    def is_error_message_displayed(self):
        """Проверка наличия сообщения об ошибке"""
        return self.is_displayed(RegistrationLocators.ERROR_MESSAGE)
    
    def register_user(self, email, password):
        """Полный процесс регистрации пользователя"""
        self.click_no_account()
        
        self.wait.until(lambda driver: self.is_displayed(RegistrationLocators.CREATE_ACCOUNT_BUTTON))
        
        self.enter_email(email)
        self.enter_password(password)
        self.enter_confirm_password(password)
        
        self.click_create_account()