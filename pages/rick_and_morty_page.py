from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as expecation
from selenium.common.exceptions import TimeoutException 

import time

class RickAndMortyPage:
    CHARACTER_NAMES = (By.XPATH, "//h2")

    def __init__(self, driver):
        self.driver = driver

    def navigate_to_homepage(self):
        self.driver.get("https://rickandmortyapi.com/")

    def get_character_names(self):
        WebDriverWait(self.driver, 10).until(
            expecation.visibility_of_element_located(self.CHARACTER_NAMES)
        )
        names = self.driver.find_elements(*self.CHARACTER_NAMES)
        return [name.text for name in names]
    
    def click_nav_option(self, option_name):
        nav_link_xpath = f"//a[text() = '{option_name}']"
        nav_link = self.driver.find_element(By.XPATH, nav_link_xpath)
        nav_link.click()
        time.sleep(2)

    def assert_page_title_visible(self, page_title):
        page_title_locator = (By.XPATH, f"//h1[text() = '{page_title}']")

        try:
            WebDriverWait(self.driver, 10).until(
                expecation.visibility_of_element_located(page_title_locator)
            )
        except TimeoutException:
            raise Exception(f"Cannot find xpath: '{page_title_locator}'")

    def assert_page_subheading_visible(self, subheading):
        subheading_locator = (By.XPATH, f"//h3[text() = '{subheading}']")

        try:
            WebDriverWait(self.driver, 10).until(
                expecation.visibility_of_element_located(subheading_locator)
            )
        except TimeoutException:
            raise Exception(f"Cannot find xpath: '{subheading_locator}'")
