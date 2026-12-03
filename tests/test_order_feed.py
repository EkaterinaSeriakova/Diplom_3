import allure

import api_client
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


def create_order_via_api(user):
    """Быстрое создание заказа через API — для проверки счётчиков."""
    ingredients = [i["_id"] for i in api_client.get_ingredients().json()["data"]]
    login = api_client.login_user(user["email"], user["password"])
    token = login.json()["accessToken"]
    response = api_client.create_order(ingredients[:2], token)
    assert response.status_code == 200, response.text
    return response.json()["order"]["number"]


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Счётчик «Выполнено за всё время» увеличивается после нового заказа")
    def test_total_counter_increases(self, driver, user):
        feed = OrderFeedPage(driver).open()
        before = feed.get_total_orders()
        create_order_via_api(user)
        driver.refresh()
        after = feed.get_total_orders()
        # стенд общий: чужие заказы могут прилететь между замерами,
        # поэтому проверяем «минимум на единицу», а не точное равенство
        assert after >= before + 1

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после нового заказа")
    def test_today_counter_increases(self, driver, user):
        feed = OrderFeedPage(driver).open()
        before = feed.get_today_orders()
        create_order_via_api(user)
        driver.refresh()
        after = feed.get_today_orders()
        assert after >= before + 1

    @allure.title("Номер нового заказа появляется в разделе «В работе»")
    def test_order_number_in_progress(self, logged_in_driver):
        page = MainPage(logged_in_driver).open()
        page.add_ingredient_to_order()
        page.click(page.ORDER_BUTTON)
        order_number = page.get_order_number_from_modal()
        # закрывать модалку не обязательно — просто переходим в ленту
        feed = OrderFeedPage(logged_in_driver).open()
        feed.wait_for_number_in_progress(order_number)
        target = feed.normalize_number(order_number)
        assert any(feed.normalize_number(n) == target
                   for n in feed.get_in_progress_numbers())
