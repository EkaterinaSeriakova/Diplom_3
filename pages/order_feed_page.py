from selenium.webdriver.common.by import By

import urls
from locators import order_feed_page_locators as loc
from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    URL = urls.FEED_URL

    def open(self):
        self.open_url(self.URL)
        return self

    def wait_feed_title_visible(self):
        return self.wait_visible(loc.FEED_TITLE)

    def _counter_value(self, label_locator):
        label = self.wait_visible(label_locator)
        for step in ("./following-sibling::p[1]", "./preceding-sibling::p[1]"):
            for el in label.find_elements(By.XPATH, step):
                if el.text.strip().isdigit():
                    return int(el.text.strip())
        return None

    def get_total_orders(self):
        return self._counter_value(loc.TOTAL_ORDERS_LABEL)

    def get_today_orders(self):
        return self._counter_value(loc.TODAY_ORDERS_LABEL)

    def get_in_progress_numbers(self):
        return [item.text.strip() for item in self.find_all(loc.IN_PROGRESS_LIST)]

    @staticmethod
    def normalize_number(number):
        """Убираем # и ведущие нули: «#04925» и «4925» — один и тот же заказ."""
        return number.replace("#", "").lstrip("0") or "0"

    def wait_for_number_in_progress(self, number):
        target = self.normalize_number(number)

        def number_in_progress(_):
            return any(self.normalize_number(n) == target
                       for n in self.get_in_progress_numbers())

        return self.wait_for_condition(number_in_progress)
