from selenium.webdriver.common.by import By

class AdvertisementLocators:
    TITLE_INPUT = (By.NAME, "title")
    DESCRIPTION_INPUT = (By.NAME, "description")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_DROPDOWN = (By.NAME, "category")
    CITY_DROPDOWN = (By.NAME, "city")
    
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")
    
    CONDITION_NEW = (By.ID, "new")
    CONDITION_USED = (By.ID, "used")
    
    USER_PROFILE_BUTTON = (By.CSS_SELECTOR, "[class*='profile']")
    MY_ADS_SECTION = (By.XPATH, "//*[contains(text(), 'Мои объявления')]")
    AD_ITEM = (By.CSS_SELECTOR, "[class*='ad-item']")