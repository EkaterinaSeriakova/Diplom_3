import random
import string


def generate_user_data():
    suffix = "".join(random.choices(string.ascii_lowercase, k=8))
    return {
        "email": f"user_{suffix}@yandex.ru",
        "password": "123456",
        "name": "Вася",
    }
