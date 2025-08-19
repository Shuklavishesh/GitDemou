import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 


expected_list = [ 'Cucumber - 1 kg', 'Raspberry - 1/4 kg', 'Strawberry - 1/4 kg']

actualList =[]


service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service = service_obj)

driver.implicitly_wait(15)  #Globally use

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/") 

driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber") 

time.sleep(10)

results = driver.find_elements(By.XPATH, "//div[@class='products']/div")  #plural hai bhau this plural and 
count = len(results)

assert count > 0

for result in results:
    
    actualList.append(result.find_element(By.XPATH, "h4").text)
    result.find_element(By.XPATH,"./div/button").click()
    
assert [e.lower() for e in expected_list] == [a.lower() for a in actualList]
    
#assert  expected_list == actualList

    
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

prices = driver.find_elements(By.CSS_SELECTOR,"tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum = sum + int(price.text)    #addition
    
print(sum)

totalAmount = int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)
assert sum == totalAmount




driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()

print(driver.find_element(By.CLASS_NAME,"promoInfo").text)
wait = WebDriverWait(driver,10)  #it target particular element it is Explicitly
wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CLASS_NAME,"promoInfo").text)



discountedAmount =  float(driver.find_element(By.CSS_SELECTOR, '.discountAmt').text)
assert totalAmount > discountedAmount

    



