import pytest
import random
import string
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
import os

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    
    driver.maximize_window()
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
    
    yield driver
    
    driver.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)

@pytest.fixture
def generate_email():
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"test_{random_string}@example.com"

@pytest.fixture
def generate_password():
    return "TestPassword123"