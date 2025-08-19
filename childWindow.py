import time

from selenium import webdriver

from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.chrome.service import Service

from selenium.webdriver.common.by import By

service_obj=Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)


#driver.implicitly_wait(2)

driver.get("https://the-internet.herokuapp.com/windows")

driver.find_element(By.LINK_TEXT,"Click Here").click()

windowOpened = driver.window_handles

driver.switch_to.window(windowOpened[1])
print(driver.find_element(By.TAG_NAME, "h3").text)
driver.close()
driver.switch_to.window(windowOpened[0])

assert "Opening a new window" == driver.find_element(By.TAG_NAME, "h3").text

time.sleep(5)