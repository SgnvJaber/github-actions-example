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
        page.goto("https://playground.atidcollege.co.il/alert-handling/index.html")
        yield
        time.sleep(3)
        page.close()

    def test01_verify_alert(self):
        page.once("dialog",lambda dialog:self.handle_alert(dialog))
        page.locator("[onclick='showSimpleAlert()']").click()
        expected_message = "Simple alert was shown and confirmed."
        actual_message = page.locator("[class='text-gray-800']").inner_text()
        assert actual_message == expected_message
    
    def test02_verify_confirm_alert(self):
        page.once("dialog",lambda dialog:self.handle_confirm_box(dialog,"accept"))
        page.locator("[onclick='showConfirmAlert()']").click()
        expected_message = "You clicked OK! Action will proceed."
        actual_message = page.locator("[class='text-gray-800']").inner_text()
        assert actual_message == expected_message
    
    def test03_verify_prompt(self):
        name = "Saed"
        page.once("dialog",lambda dialog:self.handle_prompt(dialog,name))
        page.locator("[onclick='showPromptAlert()']").click()
        expected_message = f"Hello, {name}! Welcome to our website."
        actual_message = page.locator("[class='text-gray-800']").inner_text()
        assert actual_message == expected_message

    