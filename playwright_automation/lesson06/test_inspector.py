#test_inspector.py
import pytest
from playwright.sync_api import Playwright

class TestInspector:

    @pytest.fixture(scope="class", autouse=True)
    def setup(self, playwright: Playwright):
            global browser, context, page
            browser = playwright.chromium.launch(headless=False, channel="chrome")
            context = browser.new_context()
            page = context.new_page()
            page.goto("https://atidcollege.co.il/Xamples/atid-form/")
            context.tracing.start(screenshots=True,snapshots=True,sources=True)
            yield
            context.tracing.stop(path ="trace.zip")
            page.close()

    def test_example(self) -> None:
        page.get_by_role("textbox", name="Username:").click()
        page.get_by_role("textbox", name="Username:").fill("atidUser")
        page.get_by_role("textbox", name="Username:").press("Tab")
        page.get_by_role("textbox", name="Password:").fill("atidPass")
        page.get_by_role("button", name="Login").click()
        page.get_by_role("heading", name="Welcome to the Dark Side!").click()
