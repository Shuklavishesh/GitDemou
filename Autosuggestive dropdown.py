import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Setup
service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")

# WAIT for the page to load completely
time.sleep(2)  # ⬅️ Add this BEFORE trying to find the input

# Now interact with the input
driver.find_element(By.ID, "autosuggest").send_keys("ind")

# Wait for suggestions
time.sleep(2)

Countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print(len(Countries))

for country in Countries:
    if country.text == "India":
        country.click()
        break
    
#print(driver.find_element(By.ID, "autosuggest").text)   #it not follow because it change dynamically.

##print(driver.find_element(By.ID, "autosuggest").get_attribute("value")) #it gives the name also and number.

assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "India"

