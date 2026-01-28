from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from selenium.webdriver.common.by import By


class Test_Mobile_Gestures:

    def setup_class(self):
        global driver
        dc = {}
        dc['udid'] = 'RFCX1074ZCB'
        dc['appPackage'] = 'io.appium.android.apis'
        dc['appActivity'] = '.ApiDemos'
        dc['platformName'] = 'android'
        driver = webdriver.Remote('http://localhost:4723/wd/hub', dc)


    def teardown_method(self):
        # Reset Application
        driver.reset()

    def test_01_verify_clock(self):
        #Navigate to clock:
        driver.find_element(By.XPATH,"//*[@contentDescription='Views']").click()
        driver.find_element(By.XPATH,"//*[@contentDescription='Date Widgets']").click()
        driver.find_element(By.XPATH,"//*[@contentDescription='2. Inline']").click()
        #Choose Hours
        start_hours=driver.find_element(By.XPATH,"//*[@contentDescription='12']")
        finish_hours=driver.find_element(By.XPATH,"//*[@contentDescription='9']")
        self.swipe_elements(start_hours,finish_hours,0)
        #Choose Minutes
        start_minutes=driver.find_element(By.XPATH,"//*[@contentDescription='15']")
        finish_minutes=driver.find_element(By.XPATH,"//*[@contentDescription='45']")
        self.swipe_elements(start_minutes,finish_minutes,30)
        #Verify Time
        actual_hour=driver.find_element(By.ID,"hours").text
        actual_seprator=driver.find_element(By.ID,"separator").text
        actual_minutes=driver.find_element(By.ID,"minutes").text
        actual_time=actual_hour+actual_seprator+actual_minutes
        expected_time="09:45"
        print("\nActual Time:",actual_time)
        assert  actual_time==expected_time

    def test_02_verify_menu(self):
        #Naviagte to Custom Adapter Menu
        driver.find_element(By.XPATH,"//*[@contentDescription='Views']").click()
        driver.find_element(By.XPATH,"//*[@contentDescription='Expandable Lists']").click()
        driver.find_element(By.XPATH,"//*[@contentDescription='1. Custom Adapter']").click()
        #assert driver.find_element(By.XPATH,"//*[@text='Sample action']") == "Sample action"
        assert driver.find_element(By.XPATH,"//*[@text='Sample action']").is_displayed()

    def teardown_class(self):
        driver.quit()


    def swipe_elements(self,start_element,finish_element,offset):
        #Depending on your device we may need to add small number to the y coordinate
        driver.swipe(start_element.rect["x"],start_element.rect["y"],finish_element.rect["x"],finish_element.rect["y"]+offset)
