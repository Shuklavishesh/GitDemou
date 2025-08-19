import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)

name = "Vishesh"

driver.get("https://rahulshettyacademy.com/AutomationPractice/")



driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
driver.find_element(By.ID, "alertbtn").click()

alert = driver.switch_to.alert     #This tells Selenium to switch focus from the main page to the alert box.

alertText = alert.text  #Verifying alert messages  ,Validating errors or prompts
print(alertText)  

assert name in alertText

alert.accept()    #done
#alert.dismiss()   #cancel
 
time.sleep(10)


