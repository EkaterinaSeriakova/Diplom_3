import random
import string

import api_client


def generate_user_data():
    """Уникальные данные для регистрации: email со случайным суффиксом."""
    suffix = "".join(random.choices(string.ascii_lowercase, k=8))
    return {
        "email": f"user_{suffix}@yandex.ru",
        "password": "123456",
        "name": "Вася",
    }


def create_order_via_api(user):
    """Быстрое создание заказа через API — для проверки счётчиков."""
    ingredients = [i["_id"] for i in api_client.get_ingredients().json()["data"]]
    login = api_client.login_user(user["email"], user["password"])
    token = login.json()["accessToken"]
    response = api_client.create_order(ingredients[:2], token)
    response.raise_for_status()
    return response.json()["order"]["number"]
