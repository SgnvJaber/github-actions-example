import time

from appium import webdriver
from selenium.webdriver.common.by import By

class Test_Mobile_Methods:
    def setup_class(self):
        global driver
        dc = {}
        dc['udid'] = 'RFCX1074ZCB'
        dc['appPackage'] = 'io.appium.android.apis'
        dc['appActivity'] = '.ApiDemos'
        dc['platformName'] = 'android'
        driver = webdriver.Remote('http://localhost:4723/wd/hub', dc)

    def test_01_verify_items(self):
        items=driver.find_elements(By.ID,"text1")
        count=len(items)
        assert count==12

    def test_02_print_content_element(self):
        content_element=driver.find_element(By.XPATH,"//*[@contentDescription='Content']")
        print("\nElement 'Content' Height:",content_element.rect["height"])
        print("Element 'Content' Width:",content_element.rect["width"])
        print("Element 'Content' X Coordinate:",content_element.rect["x"])
        print("Element 'Content' Y Coordinate:",content_element.rect["y"])

    def test_03_print_app_details(self):
        print("\nApplication Name: ",driver.current_activity)
        print("Device Time: ",driver.device_time)

    def test_04_is_eri_installed(self):
        assert driver.is_app_installed("com.experitest.ExperiBank")

    def test_05_print_orientation(self):
        if driver.orientation == "portrait":
            print("Device Orientation is Portrait")
        else:
            print("Device Orientation is Landscape")
        assert driver.orientation == "portrait"

    def test_06_verify_list_view_count(self):
        source=driver.page_source
        assert source.count("ListView") == 4

    def test_07_screenshots(self):
        driver.open_notifications()
        time.sleep(2)
        driver.save_screenshot("notification.png")
        driver.press_keycode(3) # Go to Device Home Page
        time.sleep(2)
        driver.save_screenshot("home.png")

    # This test may fail if phone has locker screen(i.e password,pattern...etc)
    def test_08_verify_device_lock(self):
        if not driver.is_locked():
            driver.lock()
        time.sleep(2)
        if driver.is_locked():
            driver.unlock()
        time.sleep(2)
        assert not driver.is_locked()


    def teardown_class(self):
        driver.quit()
