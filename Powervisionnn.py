import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


options = Options()
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-sandbox")
options.add_argument("--start-maximized") 
options.add_argument("--disable-blink-features=AutomationControlled")



service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)


driver.get("https://qa.powervisionott.com/")


login_icon = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Login']"))
)
login_icon.click()


phone_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "phone"))
)
phone_input.send_keys("8299445947")


send_otp_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
)
send_otp_button.click()


time.sleep(5)


driver.quit()
