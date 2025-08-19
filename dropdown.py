
"""import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select

service_obj =  Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service = service_obj)

driver.get("https://rahulshettyacademy.com/angularpractice")
driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")

#static dropdown

dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Male")
dropdown.select_by_index(0)

time.sleep(5)
driver.quit()"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager




# Set up the Chrome driver using WebDriverManager
service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)

# Open the website
driver.get("https://rahulshettyacademy.com/angularpractice")

# Fill in email and password
driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")

# Handle static dropdown
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Male")
dropdown.select_by_index(0)  # Optional — overrides previous line

# Wait to see the result
time.sleep(5)
driver.quit()