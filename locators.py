import time   #time 

from selenium import webdriver   #inside selenium webdriver

from selenium.webdriver.chrome.service import Service    #inside the selenium chrome driver 

from selenium.webdriver.common.by import By    #inside chrome

from webdriver_manager.chrome import ChromeDriverManager

service_obj = Service(ChromeDriverManager().install())

driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/client")


driver.find_element(By.LINK_TEXT, "Forgot password?").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")

driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello@1234")

driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

time.sleep(40)
driver.quit()


"""
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Set up browser
service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)

# Navigate to the site
driver.get("https://rahulshettyacademy.com/client")

# Wait for and click the "Forgot password?" link
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.LINK_TEXT, "Forgot password?"))
).click()

# Fill the form
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello@1234")

# Submit
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

time.sleep(4)
driver.quit()

"""

"""
import time   # Python's built-in time module

from selenium import webdriver   # Main Selenium WebDriver module

from selenium.webdriver.chrome.service import Service    # Chrome-specific service class

from selenium.webdriver.common.by import By    # Common locator strategies (works with ALL browsers, not just Chrome)

from webdriver_manager.chrome import ChromeDriverManager  # Auto-manages ChromeDriver downloads

# Automatically download and set up ChromeDriver
service_obj = Service(ChromeDriverManager().install())

# Launch Chrome browser
driver = webdriver.Chrome(service=service_obj)

# Navigate to the website
driver.get("https://rahulshettyacademy.com/client")

# Click on "Forgot Password?" link
driver.find_element(By.LINK_TEXT, "Forgot password?").click()

# Fill in email field (using XPath)
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")

# Fill in new password field (using CSS Selector)
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")

# Fill in confirm password field (using CSS Selector with ID)
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello@1234")

# Click the "Save New Password" button (using XPath with text)
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

# Wait 40 seconds (maybe to see results or wait for processing)
time.sleep(4)

# Close the browser
driver.quit()

"""