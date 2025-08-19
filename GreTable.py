"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

browserSortedVeggies= []

service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service = service_obj)
time.sleep(10)

#click on header
driver.find_element(By.XPATH,"//span[text()='Veg/fruit name']").click()

#collet all veggie name

veggieWebElements = driver.find_element(By.XPATH,"//tr/td[1]")

for ele in veggieWebElements:
    browserSortedVeggies.append(ele.text)
    
originalSortedlist = browserSortedVeggies.copy()
browserSortedVeggies.sort()

assert originalSortedlist == browserSortedVeggies


driver.quit()
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Setup Chrome
service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)
driver.maximize_window()

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")  # Example page

# Wait until "Veg/fruit name" header is clickable and click
WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='Veg/fruit name']"))
).click()

# Collect all veggie names from the first column
veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")

browserSortedVeggies = [ele.text for ele in veggieWebElements]

# Copy the original list
originalSortedlist = browserSortedVeggies.copy()

# Sort the list
browserSortedVeggies.sort()

# Assertion to check if already sorted
assert originalSortedlist == browserSortedVeggies, "The table is not sorted!"

print("✅ Table is sorted correctly!")

driver.quit()
