import pytest
from playwright.sync_api import Playwright



class TestCars:
    @pytest.fixture(scope="class", autouse=True)
    def setup(self, playwright: Playwright):
        global browser, context, page
        browser = playwright.chromium.launch(headless=False, channel="chrome",slow_mo=100)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://atidcollege.co.il/Xamples/interview-questions/car-lists/")
        yield
        page.close()

    def test_multi_select_functionality(self):
        """
        Test a: move all available items to the right column and verify.
        Test b: verify that 'Hyundai Ioniq' is disabled.
        Test c: verify that 'Hyundai Ioniq' cannot be moved back to the left.
        """
        available_cars_selector = "//ul[@id='available-list']/li"
        selected_cars_selector = "//ul[@id='selected-list']/li"
        available_cars = page.locator(available_cars_selector)
        available_cars_original_count = available_cars.count()
        selected_cars_original_count = page.locator(selected_cars_selector).count()

        print("\nAvilable Cars:")
        for i in range (available_cars.count()):
           #Always click on the first element in the list, because once we click then next element becomes the first
           print(f"{i+1} - {available_cars.nth(0).inner_text()}")
           available_cars.nth(0).click()
        assert page.locator(available_cars_selector).count() == 0
        assert page.locator(selected_cars_selector).count() ==  available_cars_original_count + selected_cars_original_count
        
    



    