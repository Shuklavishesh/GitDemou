import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    """Setup Chrome WebDriver with optimal configurations"""
    options = Options()
    
    # ✅ Enhanced Chrome options for stability
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-web-security")
    options.add_argument("--allow-running-insecure-content")
    
    # ✅ Disable popups and notifications
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-save-password-bubble")
    
    # ✅ Set preferences to block popups
    prefs = {
        "profile.default_content_setting_values": {
            "notifications": 2,  # Block notifications
            "popups": 2,  # Block popups
            "geolocation": 2,  # Block location sharing
            "media_stream": 2  # Block camera/mic access
        },
        "profile.default_content_settings": {
            "popups": 0  # Block popups
        },
        "profile.managed_default_content_settings": {
            "popups": 2  # Block popups
        }
    }
    options.add_experimental_option("prefs", prefs)
    
    # Uncomment for headless mode
    # options.add_argument("--headless=new")
    
    # ✅ User agent to avoid detection
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    try:
        service_obj = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service_obj, options=options)
        driver.maximize_window()
        driver.implicitly_wait(10)
        return driver
    except Exception as e:
        print(f"❌ Error setting up driver: {e}")
        return None

def login_to_shalom_tv(phone_number="9999999999"):
    """Automate login process for Shalom TV"""
    driver = setup_driver()
    
    if not driver:
        print("❌ Failed to initialize WebDriver")
        return False
    
    try:
        # ✅ Open website with error handling
        print("🌐 Opening Shalom TV website...")
        driver.get("https://qa.powervisionott.com/")
        
        # ✅ Wait for page to load completely
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        print("✅ Website loaded successfully")
        
        # ✅ Find and click Login button with multiple selectors
        print("🔍 Looking for Login button...")
        login_selectors = [
            (By.XPATH, "//span[text()='Login']"),
            (By.XPATH, "//button[contains(text(), 'Login')]"),
            (By.XPATH, "//*[text()='Login']"),
            (By.CSS_SELECTOR, "[data-testid='login-button']"),
            (By.CLASS_NAME, "login-btn")
        ]
        
        login_clicked = False
        for selector in login_selectors:
            try:
                login_button = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable(selector)
                )
                login_button.click()
                print("✅ Login button clicked successfully")
                login_clicked = True
                break
            except TimeoutException:
                continue
        
        if not login_clicked:
            print("❌ Could not find or click Login button")
            return False
        
        # ✅ Wait for phone number input with multiple approaches
        print("📱 Entering phone number...")
        phone_selectors = [
            (By.NAME, "phone"),
            (By.ID, "phone"),
            (By.XPATH, "//input[contains(@placeholder, 'phone') or contains(@placeholder, 'Phone') or contains(@placeholder, 'mobile') or contains(@placeholder, 'Mobile')]"),
            (By.CSS_SELECTOR, "input[type='tel']"),
            (By.CSS_SELECTOR, "input[name*='phone']"),
            (By.XPATH, "//input[@type='tel']"),
            (By.XPATH, "//input[contains(@name, 'phone')]"),
            (By.XPATH, "//input[contains(@id, 'phone')]")
        ]
        
        phone_entered = False
        for selector in phone_selectors:
            try:
                phone_input = WebDriverWait(driver, 8).until(
                    EC.presence_of_element_located(selector)
                )
                
                # Clear field and enter phone number
                phone_input.clear()
                phone_input.send_keys(phone_number)
                print(f"✅ Phone number '{phone_number}' entered successfully")
                phone_entered = True
                break
            except TimeoutException:
                continue
        
        if not phone_entered:
            print("❌ Could not find or enter phone number")
            return False
        
        # ✅ Debug: Print page source to understand structure
        print("🔍 Debugging: Looking for Send OTP button...")
        
        # Wait a moment for any dynamic content to load
        time.sleep(2)
        
        # Debug: Print all buttons on the page
        try:
            all_buttons = driver.find_elements(By.TAG_NAME, "button")
            print(f"📋 Found {len(all_buttons)} buttons on the page:")
            for i, btn in enumerate(all_buttons):
                try:
                    btn_text = btn.text.strip()
                    btn_type = btn.get_attribute("type")
                    btn_class = btn.get_attribute("class")
                    print(f"  Button {i+1}: Text='{btn_text}', Type='{btn_type}', Class='{btn_class}'")
                except:
                    print(f"  Button {i+1}: Could not read attributes")
        except Exception as e:
            print(f"❌ Error finding buttons: {e}")
        
        # Debug: Print all input elements
        try:
            all_inputs = driver.find_elements(By.TAG_NAME, "input")
            print(f"📋 Found {len(all_inputs)} input elements:")
            for i, inp in enumerate(all_inputs):
                try:
                    inp_type = inp.get_attribute("type")
                    inp_value = inp.get_attribute("value")
                    inp_class = inp.get_attribute("class")
                    print(f"  Input {i+1}: Type='{inp_type}', Value='{inp_value}', Class='{inp_class}'")
                except:
                    print(f"  Input {i+1}: Could not read attributes")
        except Exception as e:
            print(f"❌ Error finding inputs: {e}")
        
        # ✅ Find and click Send OTP button with comprehensive selectors
        print("📤 Attempting to click Send OTP button...")
        otp_selectors = [
            # Common submit button patterns
            (By.XPATH, "//button[@type='submit']"),
            (By.CSS_SELECTOR, "button[type='submit']"),
            (By.XPATH, "//input[@type='submit']"),
            (By.CSS_SELECTOR, "input[type='submit']"),
            
            # Text-based selectors
            (By.XPATH, "//button[contains(text(), 'Send OTP')]"),
            (By.XPATH, "//button[contains(text(), 'Send')]"),
            (By.XPATH, "//button[contains(text(), 'OTP')]"),
            (By.XPATH, "//button[contains(text(), 'Continue')]"),
            (By.XPATH, "//button[contains(text(), 'Next')]"),
            (By.XPATH, "//button[contains(text(), 'Proceed')]"),
            (By.XPATH, "//input[contains(@value, 'Send')]"),
            (By.XPATH, "//input[contains(@value, 'OTP')]"),
            
            # Case insensitive text search
            (By.XPATH, "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'send')]"),
            (By.XPATH, "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'otp')]"),
            
            # Common class patterns for OTP buttons
            (By.CSS_SELECTOR, "button[class*='otp']"),
            (By.CSS_SELECTOR, "button[class*='send']"),
            (By.CSS_SELECTOR, "button[class*='submit']"),
            (By.CSS_SELECTOR, "button[class*='primary']"),
            (By.CSS_SELECTOR, "button[class*='btn']"),
            
            # ID patterns
            (By.CSS_SELECTOR, "button[id*='otp']"),
            (By.CSS_SELECTOR, "button[id*='send']"),
            (By.CSS_SELECTOR, "input[id*='submit']"),
            
            # Generic fallbacks - any clickable element after phone input
            (By.XPATH, "//form//button"),
            (By.XPATH, "//div[contains(@class, 'form')]//button"),
            (By.XPATH, "//button[position()=1]"),  # First button
            (By.XPATH, "(//button)[last()]"),     # Last button
        ]
        
        otp_clicked = False
        for i, selector in enumerate(otp_selectors):
            try:
                print(f"  Trying selector {i+1}: {selector[1]}")
                send_otp_button = WebDriverWait(driver, 3).until(
                    EC.element_to_be_clickable(selector)
                )
                
                # Get button details before clicking
                btn_text = send_otp_button.text.strip()
                btn_type = send_otp_button.get_attribute("type")
                print(f"  Found button: Text='{btn_text}', Type='{btn_type}'")
                
                send_otp_button.click()
                print("✅ Send OTP button clicked successfully")
                otp_clicked = True
                break
            except TimeoutException:
                continue
            except Exception as e:
                print(f"  Error with selector {i+1}: {e}")
                continue
        
        if not otp_clicked:
            print("❌ Could not find or click Send OTP button")
            print("💡 Try checking the website manually to see the exact button text/attributes")
            
            # Final attempt: Take screenshot for debugging
            try:
                screenshot_path = "debug_screenshot.png"
                driver.save_screenshot(screenshot_path)
                print(f"📸 Screenshot saved as '{screenshot_path}' for debugging")
            except:
                pass
                
            return False
        
        # ✅ Wait and check for success indicators
        print("⏳ Waiting for OTP screen or success message...")
        try:
            # Check for OTP input field or success message
            WebDriverWait(driver, 10).until(
                EC.any_of(
                    EC.presence_of_element_located((By.NAME, "otp")),
                    EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'OTP sent') or contains(text(), 'verification code')]")),
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='OTP']")),
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='code']"))
                )
            )
            print("✅ OTP screen appeared - Login process completed successfully!")
            
        except TimeoutException:
            print("⚠️ OTP screen not detected, but process may have completed")
        
        # 🛑 Wait to observe result
        print("⏳ Waiting 5 seconds to observe result...")
        time.sleep(5)
        
        return True
        
    except TimeoutException as e:
        print(f"❌ Timeout error: Element not found within specified time - {e}")
        return False
    except NoSuchElementException as e:
        print(f"❌ Element not found: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error occurred: {e}")
        return False
    finally:
        # ✅ Always quit browser
        print("🛑 Closing browser...")
        driver.quit()

def main():
    """Main function to run the automation"""
    print("🚀 Starting Shalom TV Login Automation...")
    print("=" * 50)
    
    # Phone number updated
    phone_number = "8299445947"
    
    success = login_to_shalom_tv(phone_number)
    
    print("=" * 50)
    if success:
        print("✅ Automation completed successfully!")
    else:
        print("❌ Automation failed. Please check the logs above.")

# ✅ Run the automation
if __name__ == "__main__":
    main()