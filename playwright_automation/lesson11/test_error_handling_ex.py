import time
from playwright.sync_api import Playwright
import pytest


class TestErrorHandlingEx:

    @pytest.fixture(scope="class",autouse=True)
    def setup(self,playwright:Playwright):
        global browser,context,page 
        browser = playwright.chromium.launch(headless=False,channel="chrome", slow_mo=1000)
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(10 * 1000)
        page.goto("https://atidcollege.co.il/Xamples/ex_synchronization.html")
        yield
        time.sleep(3)
        page.close()
        context.close()
        browser.close()

    def test01_verify_check_box_gone_with_try_except(self):
        try:
            page.locator("[id='btn']").click()
            time.sleep(5)
            page.locator("[id='checkbox']").click()
            print("\nTest - Failed! Checkbox is still here")
        except Exception as e:
            print("\nTest - Pass! Checkbox is gone!")
    
    def test02_verify_check_box_gone_no_try_except(self):
        page.reload()
        page.locator("[id='btn']").click()
        time.sleep(5)
        check_boxes = page.locator("[id='checkbox']").all()
        assert len(check_boxes) == 0
        #assert page.locator("[id='checkbox']").count() == 0 #Another Option