from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    URL = "https://stellarburgers.education-services.ru/feed"

    # заголовок страницы ленты — по нему проверяем, что переход состоялся
    FEED_TITLE = (By.XPATH, '//h1[contains(text(), "Лента заказов")]')

    # В реальной разметке «за все время» — без «ё», а число может стоять
    # до или после подписи, поэтому берём оба соседних <p>
    TOTAL_ORDERS_LABEL = (By.XPATH, '//p[contains(text(), "Выполнено за все время")]')
    TODAY_ORDERS_LABEL = (By.XPATH, '//p[contains(text(), "Выполнено за сегодня")]')
    IN_PROGRESS_LIST = (
        By.XPATH, '//p[contains(text(), "В работе")]/following-sibling::ul//li')

    def open(self):
        self.driver.get(self.URL)
        return self

    def _counter_value(self, label_locator):
        label = self.wait_visible(label_locator)
        for step in ("./following-sibling::p[1]", "./preceding-sibling::p[1]"):
            for el in label.find_elements(By.XPATH, step):
                if el.text.strip().isdigit():
                    return int(el.text.strip())
        return None

    def get_total_orders(self):
        return self._counter_value(self.TOTAL_ORDERS_LABEL)

    def get_today_orders(self):
        return self._counter_value(self.TODAY_ORDERS_LABEL)

    def get_in_progress_numbers(self):
        return [item.text.strip() for item in self.find_all(self.IN_PROGRESS_LIST)]

    @staticmethod
    def normalize_number(number):
        """Убираем # и ведущие нули: «#04925» и «4925» — один и тот же заказ."""
        return number.replace("#", "").lstrip("0") or "0"

    def wait_for_number_in_progress(self, number, timeout=30):
        target = self.normalize_number(number)
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: any(
            self.normalize_number(n) == target
            for n in self.get_in_progress_numbers()))
