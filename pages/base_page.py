from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

class BasePage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
    
    def click(self, locator, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
            element.click()
            print(f"Кликнут элемент: {locator}")
            time.sleep(1)  # Небольшая пауза после клика
        except TimeoutException:
            print(f"Не удалось кликнуть элемент: {locator}")
            # Сохраняем скриншот для отладки
            self.driver.save_screenshot(f"error_click_{time.time()}.png")
            raise
    
    def send_keys(self, locator, text, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
            print(f"Введен текст '{text}' в элемент: {locator}")
        except TimeoutException:
            print(f"Не удалось найти элемент для ввода: {locator}")
            self.driver.save_screenshot(f"error_send_keys_{time.time()}.png")
            raise
    
    def get_text(self, locator, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return element.text
        except TimeoutException:
            print(f"Не удалось получить текст элемента: {locator}")
            return ""
    
    def is_displayed(self, locator, timeout=5):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except:
            return False
    
    def wait_for_url_change(self, original_url, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.current_url != original_url
        )