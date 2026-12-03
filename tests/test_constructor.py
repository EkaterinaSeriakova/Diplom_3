import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.feature("Конструктор")
class TestConstructor:

    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_tab_switch(self, driver):
        page = MainPage(driver).open()
        page.click_order_feed_tab()
        page.click_constructor_tab()
        assert page.wait_visible(page.CONSTRUCTOR_TITLE)

    @allure.title("Переход по клику на «Лента заказов»")
    def test_order_feed_tab_switch(self, driver):
        page = MainPage(driver).open()
        page.click_order_feed_tab()
        feed = OrderFeedPage(driver)
        assert feed.wait_visible(feed.FEED_TITLE)

    @allure.title("Клик по ингредиенту открывает окно с деталями")
    def test_ingredient_modal_opens(self, driver):
        page = MainPage(driver).open()
        page.open_ingredient_modal()
        assert page.wait_visible(page.INGREDIENT_MODAL_TITLE)

    @allure.title("Окно с деталями закрывается крестиком")
    def test_modal_closes_by_cross(self, driver):
        page = MainPage(driver).open()
        page.open_ingredient_modal()
        page.close_ingredient_modal()
        assert page.wait.until(
            EC.invisibility_of_element_located(page.INGREDIENT_MODAL_TITLE))

    @allure.title("Счётчик ингредиента увеличивается после добавления в заказ")
    def test_ingredient_counter_increases(self, driver):
        page = MainPage(driver).open()
        before = page.get_ingredient_counter_value()
        page.add_ingredient_to_order()
        after = page.get_ingredient_counter_value()
        # булка ставится в конструктор дважды (верх и низ), поэтому +2 —
        # ожидаемое поведение приложения. Требование задания — «счётчик
        # увеличивается», поэтому проверяем именно рост, а не точное число.
        assert after > before
