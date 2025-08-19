"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

from pageObjects.login import LoginPage

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_e2e(browserInstance):
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/angularpractice/")

    loginPage = LoginPage(driver)
    loginPage.login()

    driver.find_element(By.ID, "username").send_keys("rahulshettyacademy")
    driver.find_element(By.NAME, "password").send_keys("learning")
    driver.find_element(By.ID, "signInBtn").click()

    # Navigate to shop page
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='shop']"))).click()

    # Add product to cart
    products = driver.find_elements(By.XPATH, "//div[@class='card h-100']")
    for product in products:
        productName = product.find_element(By.XPATH, "div/h4/a").text
        if productName == "Blackberry":
            product.find_element(By.XPATH, "div/button").click()
            break

    driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()

    driver.find_element(By.XPATH, "//button[@class='btn btn-success']").click()
    driver.find_element(By.ID, "country").send_keys("ind")

    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.LINK_TEXT, "India")))
    driver.find_element(By.LINK_TEXT, "India").click()

    checkbox = driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']/label/input")
    if not checkbox.is_selected():
        checkbox.click()

    driver.find_element(By.CSS_SELECTOR, "[type='submit']").click()

    successText = driver.find_element(By.CLASS_NAME, "alert-success").text
    assert "Success! Thank you!" in successText

    driver.quit()




"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from pageObjects.login import LoginPage
from pageObjects.shop import ShopPage 

test_data_path = '../data/tsest_e2e.json'
with open(test_data_path):
    
 


  def test_e2e(browserInstance):
    driver = browserInstance

    driver.get("https://rahulshettyacademy.com/angularpractice/")
    
    loginPage = LoginPage(driver)
    shop_page = loginPage.login(username:"rahulshettyacademy" , password:"learning")
    shop_page = ShopPage(driver)
    shop_page.addproduct_to_cart("Blackberry")
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()
   

   
   
