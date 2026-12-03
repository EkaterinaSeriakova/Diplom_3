from selenium.webdriver.common.by import By

import urls
from locators import main_page_locators as loc
from pages.base_page import BasePage


class MainPage(BasePage):
    URL = urls.MAIN_URL

    def open(self):
        self.open_url(self.URL)
        return self

    def open_ingredient_modal(self):
        self.click(loc.BUN_CARD)

    def close_ingredient_modal(self):
        self.click(loc.MODAL_CLOSE_BUTTON)

    def wait_ingredient_modal_visible(self):
        return self.wait_visible(loc.INGREDIENT_MODAL_TITLE)

    def click_order_button(self):
        self.click(loc.ORDER_BUTTON)


    def wait_constructor_title_visible(self):
        return self.wait_visible(loc.CONSTRUCTOR_TITLE)

    def wait_ingredient_modal_closed(self):
        return self.wait_invisible(loc.INGREDIENT_MODAL_TITLE)

    def wait_ingredient_modal_visible(self):
        return self.wait_visible(loc.INGREDIENT_MODAL_TITLE)

    def click_order_button(self):
        self.click(loc.ORDER_BUTTON)


    def wait_order_button_visible(self):
        return self.wait_visible(loc.ORDER_BUTTON)

    def get_ingredient_counter_value(self):
        """В карточке два числа: цена и счётчик. Счётчик — тот, что не равен цене."""
        card = self.wait_visible(loc.BUN_CARD)
        numbers = [p.text.strip() for p in card.find_elements(By.TAG_NAME, "p")
                   if p.text.strip().isdigit()]
        for value in numbers:
            if value != loc.BUN_PRICE:
                return int(value)
        return 0

    def add_ingredient_to_order(self):
        source = self.wait_visible(loc.BUN_CARD)
        target = self.wait_present(loc.CONSTRUCTOR_BUN_SLOT)
        self.html5_drag_and_drop(source, target)

    def get_order_number_from_modal(self):
        """Ждём, пока в модалке вместо заглушки 9999 появится реальный номер."""
        def number_ready(_):
            elements = self.find_all(loc.ORDER_NUMBER_IN_MODAL)
            if not elements:
                return False
            text = elements[0].text.strip()
            return text if text and text != "9999" else False

        return self.wait_for_condition(number_ready)

    def open_personal_account(self):
        self.click(loc.PERSONAL_ACCOUNT_BUTTON)
