import time
from appium import webdriver
from selenium.webdriver.common.by import By

class TestMobileExecution:

    
    def setup_class(self):
        global driver
        dc = {}
        dc['udid'] = 'RFCX1074ZCB'
        dc['appPackage'] = 'com.atidcollege.todolist'
        dc['appActivity'] = '.MainActivity'
        dc['platformName'] = 'android'
        driver = webdriver.Remote('http://localhost:4723/wd/hub',dc)
        driver.implicitly_wait(10)

    def teardown_class(self):
        time.sleep(3)
        driver.quit()

    def test01_verify_execution(self):
        #driver.find_element(By.ID,"todo-input").send_keys("Buy Milk") #Another Option         
        driver.find_element(By.XPATH,"//*[@id='todo-input']").send_keys("Buy Milk")
        driver.find_element(By.XPATH,"//*[@text='Add Task']").click()
        driver.find_element(By.XPATH,"//*[@text='Clear All Tasks']").click()