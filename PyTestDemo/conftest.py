import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture(scope="class")
def browserInstance(request):
    browser_name = request.config.getoption("browser_name")
    service_obj = Service
    if browser_name == "chrome": 
        driver = webdriver.Chrome(service=service_obj)
        driver.implicitly_wait(5)
        
    elif browser_name == "firefox":
        driver = webdriver.Firefox(service=service_obj) 
        driver.implicitly_wait(5)
        
        driver.implicitly(4)
    yield driver      #before test function execution
    driver.close()     #post your test function execution








'''
def setup():
    print("I will be executing first")
    yield
    print(" I will executed last")
  
  
  
  
@pytest.fixture()
  
def dataLoad():
    print("user profile data is being created")
    return ["Rahul","Shetty","rahulshettyacademy.com"]



@pytest.fixture(params=[("chrome","Rahul","shetty"),("Firefox","Rahul"), ("IE","SS")])  
def crossBrowser(request):
    return request.param

'''
