from pages.base_page import BasePage
from locators.login_locators import LoginLocators

class LoginPage(BasePage):
    def click_login(self):
        """Клик на кнопку 'Войти' в форме авторизации"""
        self.click(LoginLocators.LOGIN_BUTTON)
    
    def enter_email(self, email):
        """Ввод email в форме авторизации"""
        self.send_keys(LoginLocators.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Ввод пароля в форме авторизации"""
        self.send_keys(LoginLocators.PASSWORD_INPUT, password)
    
    def login_user(self, email, password):
        """Полный процесс авторизации пользователя"""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()