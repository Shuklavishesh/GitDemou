class Checkout_Confirmation:
    def __init__(self,driver):
        self.checkout_button = (By.XPATH, "//button[@class='btn btn success']").click()
        self.country_input = (By.ID, "country").send_keys("ind")
        self.country_option = (By.LINK_TEXT,"India").click()
        self.checkboxes = (By.XPATH,"//div[@class='checkboxes checkboxes-primary']").click()
        self.submit_button = (By.CSS_SELECTOR,"[type='submit']").click()
        self.success_message = (By.CLASS_NAME,"alert-success").text
        
        
        
    def checkout(self):
         #driver.find_element(By.CSS_SELECTOR,"a['class*='btn-primary']").click() 
         self. driver.find_element(*self.checkout_button).click()
        
        
        
        
    def enter_delivery_address(self,countryName):
        
        self.driver.find_element(By.ID, "country_input").send_keys(countryName)
        wait = WebDriverWait(driver,10)
        wait.until(expected_conditions.presence_of_element_located(self.country_option))
        self.driver.find_element(self.country_option).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit_button).click()
        
        
    def validate_order(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = Checkout_Confirmation(self.driver)
        
    
    
        
        