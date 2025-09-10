from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as expectation
from selenium.common.exceptions import TimeoutException
import time

try:
    service = webdriver.chrome.service.Service(executable_path='./chromedriver')
    driver = webdriver.Chrome(service=service)

    driver.get("https://rickandmortyapi.com/")

    try:
        page_title_element = WebDriverWait(driver, 10).until(
            expectation.visibility_of_element_located((By.XPATH, "//h1[text()='The Rick and Morty API']"))
        )
        print("Element found successfully!")
        
    except TimeoutException:
        print("Error: The element with the given XPath was not found within the 10-second timeout.")
        
    time.sleep(3)

except Exception as e:
    print(f"An error occured when running the tests: {e} ")

finally:
    print("Finished tests, closing the browser!")
    if 'driver' in locals():
        driver.quit()