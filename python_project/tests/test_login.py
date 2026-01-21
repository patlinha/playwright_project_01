import pytest
from playwright.sync_api import expect

from python_project.helper.config import VALID_CREDENTIALS


def test_successfully_login(setup_load_page, validation):
    login_page = setup_load_page
    login_page.perform_login(VALID_CREDENTIALS["email"], VALID_CREDENTIALS["password"])
    validation.validate_user_logged_in()

@pytest.mark.paremetrize("username, password, error_message",
                         [
                             ("wrong_username", "valid_password", "A senha que você inseriu está incorreta."),
                             ("valid_username", "wrong_password", "A senha que você inseriu está incorreta."),
                             ("", "valid_password", "A senha que você inseriu está incorreta."),
                             ("valid_username", "", "A senha que você inseriu está incorreta.")
                         ])
def test_failed_login(setup_load_page, validation, username, password, error_message):
    login_page = setup_load_page
    login_page.perform_login(username, password)
    validation.validate_user_failed_login(error_message)