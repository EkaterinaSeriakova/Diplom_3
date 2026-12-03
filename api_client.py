import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"


def register_user(email, password, name):
    return requests.post(f"{BASE_URL}/auth/register",
                         json={"email": email, "password": password, "name": name})


def login_user(email, password):
    return requests.post(f"{BASE_URL}/auth/login",
                         json={"email": email, "password": password})


def get_ingredients():
    return requests.get(f"{BASE_URL}/ingredients")


def create_order(ingredients, token):
    return requests.post(f"{BASE_URL}/orders",
                         json={"ingredients": ingredients},
                         headers={"Authorization": token})
