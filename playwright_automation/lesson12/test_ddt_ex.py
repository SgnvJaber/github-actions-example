import time
from playwright.sync_api import Playwright
import pytest


keys = "keyword,expected_header"
data = [
        ("Automation","Automation"),
        ("Israel","Israel"),
        ("BlahBlah","Search results")
    ]

class TestDataDrivenEx:

    @pytest.fixture(scope="class",autouse=True)
    def setup(self,playwright:Playwright):
        global browser,context,page 
        browser = playwright.chromium.launch(headless=False,channel="chrome", slow_mo=1000)
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(10 * 1000)
        yield
        time.sleep(3)
        page.close()
        context.close()
        browser.close()


    @pytest.mark.parametrize(keys,data)
    def test01_verify_wiki_search(self,keyword,expected_header):
        page.goto("https://www.wikipedia.org/")
        page.select_option("[id='searchLanguage']",value="en")
        page.locator("[id='searchInput']").fill(keyword)
        page.locator("button[type='submit']").click()
        actual_header = page.locator("[id='firstHeading']").inner_text()
        print(f"\nThe actual header is {actual_header}")
        assert actual_header == expected_header
