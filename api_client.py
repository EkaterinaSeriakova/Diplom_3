import requests

import urls


def register_user(email, password, name):
    return requests.post(urls.API_REGISTER,
                         json={"email": email, "password": password, "name": name})


def login_user(email, password):
    return requests.post(urls.API_LOGIN,
                         json={"email": email, "password": password})


def get_ingredients():
    return requests.get(urls.API_INGREDIENTS)


def create_order(ingredients, token):
    return requests.post(urls.API_ORDERS,
                         json={"ingredients": ingredients},
                         headers={"Authorization": token})
