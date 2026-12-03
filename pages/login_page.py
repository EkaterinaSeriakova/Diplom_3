import urls

from locators.login_page_locators import EMAIL_FIELD, LOGIN_BUTTON, PASSWORD_FIELD
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = urls.LOGIN_URL

    def open(self):
        self.open_url(self.URL)
        return self

    def fill_email(self, email):
        self.wait_visible(EMAIL_FIELD).send_keys(email)

    def fill_password(self, password):
        self.wait_visible(PASSWORD_FIELD).send_keys(password)

    def click_login_button(self):
        self.click(LOGIN_BUTTON)
