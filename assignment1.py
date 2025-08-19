from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import Select 
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service_obj = Service(ChromeDriverManager().install())

driver = webdriver.Chrome(service=service_obj)
driver.maximize_window()

driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.find_element(By.NAME, "username").send_keys("mentor@rahulshettyacademy.com")  #autofill username
driver.find_element(By.ID, "password").send_keys("learning")
driver.find_element(By.CSS_SELECTOR, "input[name='username']").click()

dropdown =  Select(driver.find_element(By.TAG_NAME, "select"))
dropdown.select_by_visible_text("Student")
driver.find_element(By.ID, "terms").click()
driver.find_element(By.ID, "signInBtn").click()

time.sleep(4) 
driver.quit()
    