from playwright.async_api import expect
from playwright.sync_api import Page

from python_project.helper.utils import LogLevel, log_message, take_screenshot
from python_project.page_objects.base_page import BasePage
from python_project.page_objects.main_page import MainPage

class LoginPage(BasePage):
    def __init__(self, page:Page):
        super().__init__(page)
        self.username_field = self.page.locator("[name = 'email']")
        self.password_field = self.page.locator("[name = 'pass']")
        self.login_button = self.page.locator("[name = 'login']")
        self.error_message = self.page.locator("//*[@id='loginform'']/div[2]/div[2]")

    def get_error_message(self, expected_error_message):
        return self.error_message.locator(f"//div[contains(text(),'{expected_error_message}')]")

    def perform_login(self, username: str, password: str):
        log_message(self.logger, "performing login", level=LogLevel.INFO)
        self.type_text(self.username_field, username)
        self.type_text(self.password_field, password)
        self.click_element(self.login_button)
        if self.login_button.is_visible():
            log_message(self.logger,"login failed", level=LogLevel.ERROR)
            take_screenshot(self.page, "login failed")
            return None
        return MainPage(self.page)