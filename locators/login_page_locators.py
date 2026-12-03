from selenium.webdriver.common.by import By

# в разметке label может стоять до или после input, поэтому ищем
# поле внутри общего блока с подписью — работает в обоих вариантах
EMAIL_FIELD = (
    By.XPATH, '//label[contains(text(), "Email")]/parent::div//input')
PASSWORD_FIELD = (
    By.XPATH, '//label[contains(text(), "Пароль")]/parent::div//input')
LOGIN_BUTTON = (By.XPATH, '//button[contains(text(), "Войти")]')
