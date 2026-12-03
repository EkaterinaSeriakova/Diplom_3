from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://stellarburgers.education-services.ru/login"

    # в разметке label может стоять до или после input, поэтому ищем
    # поле внутри общего блока с подписью — работает в обоих вариантах
    EMAIL_FIELD = (
        By.XPATH, '//label[contains(text(), "Email")]/parent::div//input')
    PASSWORD_FIELD = (
        By.XPATH, '//label[contains(text(), "Пароль")]/parent::div//input')
    LOGIN_BUTTON = (By.XPATH, '//button[contains(text(), "Войти")]')

    def open(self):
        self.driver.get(self.URL)
        return self

    def fill_email(self, email):
        self.wait_visible(self.EMAIL_FIELD).send_keys(email)

    def fill_password(self, password):
        self.wait_visible(self.PASSWORD_FIELD).send_keys(password)

    def click_login_button(self):
        self.click(self.LOGIN_BUTTON)
