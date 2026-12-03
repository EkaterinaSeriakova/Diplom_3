from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException
from pages.base_page import BasePage


class MainPage(BasePage):
    URL = "https://stellarburgers.education-services.ru/"

    CONSTRUCTOR_TITLE = (By.XPATH, '//h1[contains(text(), "Соберите бургер")]')

    # Карточка булки — кликаем по всей ссылке, а не по тексту внутри:
    # клик по <p> иногда перехватывается соседними элементами
    BUN_CARD = (
        By.XPATH, '//a[.//p[contains(text(), "Краторная булка N-200i")]]')
    # цена булки — чтобы отличить её от счётчика при поиске цифр в карточке
    BUN_PRICE = "1255"

    INGREDIENT_MODAL_TITLE = (By.XPATH, '//h2[contains(text(), "Детали ингредиента")]')
    MODAL_CLOSE_BUTTON = (By.XPATH, '//button[contains(@class, "Modal_modal__close")]')

    # слот конструктора: тег заранее не знаем, ищем любой элемент с текстом
    CONSTRUCTOR_BUN_SLOT = (
        By.XPATH, '//*[contains(text(), "Перетяните булочку сюда")]')

    ORDER_BUTTON = (By.XPATH, '//button[contains(text(), "Оформить заказ")]')
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, '//p[contains(text(), "Личный")]')

    # модалка заказа всегда в DOM (с заглушкой 9999) — ограничиваем поиск ею
    ORDER_MODAL_XPATH = (
        '//section[contains(@class, "Modal")]'
        '[.//p[contains(text(), "идентификатор заказа")]]')
    ORDER_NUMBER_IN_MODAL = (
        By.XPATH,
        ORDER_MODAL_XPATH + '//*[contains(@class, "text_type_digits-large")]')
    ORDER_MODAL_CLOSE = (
        By.XPATH, ORDER_MODAL_XPATH + '//button[contains(@class, "Modal_modal__close")]')

    def open(self):
        self.driver.get(self.URL)
        return self

    def open_ingredient_modal(self):
        self.click(self.BUN_CARD)

    def close_ingredient_modal(self):
        self.click(self.MODAL_CLOSE_BUTTON)

    def get_ingredient_counter_value(self):
        """В карточке два числа: цена и счётчик. Счётчик — тот, что не равен цене."""
        card = self.wait_visible(self.BUN_CARD)
        numbers = [p.text.strip() for p in card.find_elements(By.TAG_NAME, "p")
                   if p.text.strip().isdigit()]
        for value in numbers:
            if value != self.BUN_PRICE:
                return int(value)
        return 0

    def add_ingredient_to_order(self):
        source = self.wait_visible(self.BUN_CARD)
        target = self.wait_present(self.CONSTRUCTOR_BUN_SLOT)
        self.html5_drag_and_drop(source, target)

    def get_order_number_from_modal(self):
        """Ждём, пока в модалке вместо заглушки 9999 появится реальный номер."""
        def number_ready(d):
            try:
                text = d.find_element(*self.ORDER_NUMBER_IN_MODAL).text.strip()
                return text if text and text != "9999" else False
            except NoSuchElementException:
                return False
        wait = WebDriverWait(self.driver, 20)
        return wait.until(number_ready)

    def open_personal_account(self):
        self.click(self.PERSONAL_ACCOUNT_BUTTON)
