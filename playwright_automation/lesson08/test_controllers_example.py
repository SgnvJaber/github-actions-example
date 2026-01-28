import time
import pytest
from playwright.sync_api import Playwright


class TestControllersExample:
    @pytest.fixture(scope="class", autouse=True)
    def setup(self, playwright: Playwright):
        global browser, context, page
        browser = playwright.chromium.launch(headless=False, channel="chrome",slow_mo=100)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://playground.atidcollege.co.il/checkout-flow/index.html")
        yield
        time.sleep(3)
        page.close()

    def test01_verify_products(self):
        #Using Playwright List
        # products = page.locator("[class='font-medium text-lg mb-2']")
        # print("\nProducts:")
        # for i in range(products.count()):
        #     print(f"{i+1} - {products.nth(i).inner_text()}")
        
        #Using Python List
        products = page.locator("[class='font-medium text-lg mb-2']").all()
        print("\nProducts:")
        for i,product in enumerate(products):
            print(f"{i+1} - {product.inner_text()}")
        
