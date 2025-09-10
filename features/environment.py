from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService

def before_scenario(context, scenario):
    service = ChromeService(executable_path='./chromedriver')
    context.driver = webdriver.Chrome(service=service)

def after_scenario(context, scenario):
    context.driver.quit()