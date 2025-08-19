from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--headless")   # it use for when condition not show.
chrome_options.add_argument("--ignore-certificate-errors")   #it protect  from the error in chrome

service_obj =  Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj, options=chrome_options)
driver.implicitly_wait(2)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")  #execution Javascript
time.sleep(2)

driver.get_screenshot_as_file("screen.png")
print("✅ Screenshot saved as screen.png")


driver.quit()