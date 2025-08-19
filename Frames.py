import time 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service_obj = Service(ChromeDriverManager().install()) 
driver = webdriver(service=service_obj)

driver.get("https://the-internet.herokuapp.com/iframe")

driver.switch_to.frame("mce_0_ifr")

driver.find_element(By.ID, "tinymce").clear()
driver.find_element(By.ID, "tinymce").send.keys("I am able to automate frames")
print(driver.find_element(By.CSS_SELECTOR,"h3").text)


