from pages.base_page import BasePage
from locators.advertisement_locators import AdvertisementLocators
from selenium.webdriver.support.ui import Select

class AdvertisementPage(BasePage):
    def enter_title(self, title):
        self.send_keys(AdvertisementLocators.TITLE_INPUT, title)
    
    def enter_description(self, description):
        self.send_keys(AdvertisementLocators.DESCRIPTION_INPUT, description)
    
    def enter_price(self, price):
        self.send_keys(AdvertisementLocators.PRICE_INPUT, str(price))
    
    def select_category(self, category):
        dropdown = Select(self.driver.find_element(*AdvertisementLocators.CATEGORY_DROPDOWN))
        dropdown.select_by_visible_text(category)
    
    def select_city(self, city):
        dropdown = Select(self.driver.find_element(*AdvertisementLocators.CITY_DROPDOWN))
        dropdown.select_by_visible_text(city)
    
    def select_condition(self, condition="new"):
        if condition == "new":
            self.click(AdvertisementLocators.CONDITION_NEW)
        else:
            self.click(AdvertisementLocators.CONDITION_USED)
    
    def click_publish(self):
        self.click(AdvertisementLocators.PUBLISH_BUTTON)
    
    def click_user_profile(self):
        self.click(AdvertisementLocators.USER_PROFILE_BUTTON)
    
    def is_my_ads_section_displayed(self):
        return self.is_displayed(AdvertisementLocators.MY_ADS_SECTION)
    
    def get_ad_items_count(self):
        elements = self.driver.find_elements(*AdvertisementLocators.AD_ITEM)
        return len(elements)
    
    def create_advertisement(self, title, description, price, category, city, condition="new"):
        self.enter_title(title)
        self.enter_description(description)
        self.enter_price(price)
        self.select_category(category)
        self.select_city(city)
        self.select_condition(condition)
        self.click_publish()