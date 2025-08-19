"""
from selenium import webdriver

#chrome_options = webdriver.ChromeOption() 

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("headless")
chrome_options.add_argument("--ignore-certification-errors")

driver = webdriver.Chrome(executable_path="C:\\chromedriver.exe",options=chrome_options)

driver.gets("https://rahulshetty.com/angularpractice/")

print(driver.title)
"""


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Chrome options
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--headless")  # run in headless mode
chrome_options.add_argument("--ignore-certificate-errors")

# Create driver
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)

# Open website
driver.get("https://rahulshetty.com/angularpractice/")

# Print page title
print(driver.title)

# Close browser
driver.quit()
