import time
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By               #module   #submodule
from webdriver_manager.chrome import ChromeDriverManager

# Automatically manage ChromeDriver
service_obj = Service(ChromeDriverManager().install())

# Rest of your code remains the same
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/angularpractice/")

driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID, "exampleCheck1").click()

driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Rahul")

driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()

#static dropdown
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")
dropdown.select_by_index(0)

#tagname[@attribute='value']
driver.find_element(By.XPATH, "//input[@type='submit']").click()

#for xpath
message = driver.find_element(By.CLASS_NAME, "alert-success").text     #msg
print(message)

assert "Success" in message  #decide pass fail cases

driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("helloagain")
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").clear()

time.sleep(4)
driver.quit()