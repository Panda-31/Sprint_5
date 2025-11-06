from selenium.webdriver.common.by import By

class LoginLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    
    FORGOT_PASSWORD = (By.XPATH, "//button[contains(text(), 'Забыли пароль?')]")