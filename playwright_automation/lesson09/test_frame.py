import time
import pytest
from playwright.sync_api import Playwright


class TestControllersExample:
    def handle_alert(self, dialog):
        print("\nAlert text is: " + dialog.message)
        dialog.accept()

    def handle_prompt(self, dialog, text):
        print("Prompt text is: " + dialog.message)
        # A text to enter in prompt. Does not cause any effects if the dialog's type is not prompt.
        dialog.accept(text)

    def handle_confirm_box(self, dialog, status):
        print("Confirm Box text is: " + dialog.message)
        if status == "accept":
            dialog.accept()
        else:
            print("Confirm Box text is: " + dialog.message)
            dialog.dismiss()


    @pytest.fixture(scope="class", autouse=True)
    def setup(self, playwright: Playwright):
        global browser, context, page
        browser = playwright.chromium.launch(headless=False, channel="chrome",slow_mo=100)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://the-internet.herokuapp.com/iframe")
        yield
        time.sleep(3)
        page.close()

    def test01_verify_frame(self):
        message = page.frame_locator("[id='mce_0_ifr']").locator("//body[@id='tinymce']/p").inner_text() 
        print(f"\nThe message is:{message}")
        expected_message = "Your content goes here."
        assert message == expected_message