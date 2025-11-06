from selenium.webdriver.common.by import By

class RegistrationLocators:
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    
    HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Уже есть аккаунт')]")
    
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    CONFIRM_PASSWORD_INPUT = (By.NAME, "submitPassword")
    
    ERROR_FIELD = (By.CSS_SELECTOR, "[class*='error']")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Ошибка')]")