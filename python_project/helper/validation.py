from playwright.sync_api import expect

from python_project.helper.utils import log_message, LogLevel, take_screenshot
from python_project.page_objects.base_page import BasePage

class AppValidation(BasePage):
    def __init__(self, setup_all_pages):
        self.login_page, self.main_page = setup_all_pages
        super().__init__(self.login_page)

    def validate_user_logged_in(self):
        login_button = self.login_page.login_button
        try:
            expect(login_button).not_to_be_visible(),"failed to login"
        except Exception as e:
            log_message(self.logger, "login failed",LogLevel.ERROR)
            take_screenshot(self.page,"failed login")
            raise Exception("login failed, the login button still appears") from e

    def validate_user_failed_login(self, expected_error_message):
        login_button = self.login_page.login_button
        get_error_message = self.login_page.get_error_message(expected_error_message)
        expect(get_error_message).to_be_visible(), "expected error message mismatch"

        try:
            expect(login_button).to_be_visible(),"login button was expected to be hidden, but it was visible"
        except Exception as e:
            log_message(self.logger, "login button was expected to be hidden, but it was visible", LogLevel.ERROR)
            take_screenshot("login button was expected to be hidden, but it was visible")
            raise Exception ("login failed: login button did not disappear") from e
