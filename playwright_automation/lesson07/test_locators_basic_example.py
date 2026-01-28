import pytest
from playwright.sync_api import Playwright


class TestLocatorsBasicExample:
    @pytest.fixture(scope="class", autouse=True)
    def setup(self, playwright: Playwright):
        global browser, context, page
        browser = playwright.chromium.launch(headless=False, channel="chrome",slow_mo=100)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://atidcollege.co.il/Xamples/atid-form/")
        yield
        page.close()

    def test01_verify_example(self):
        login_header = page.locator("h2")
        username_field = page.locator("[id='username']")
        password_field = page.locator("[id='password']")
        submit_button = page.locator("[type='submit']")

        #Bonus:
        username_field.fill("atidUser")
        password_field.fill("atidPass")
        submit_button.click()

      
        
