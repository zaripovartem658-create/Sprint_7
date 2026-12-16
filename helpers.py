import random
import string

import requests

from urls import Urls


def generate_random_string(length=10):
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))


def register_new_courier_and_return_login_password():
    """Создаёт уникального курьера; возвращает логин, пароль и имя либо []."""
    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()
    payload = {"login": login, "password": password, "firstName": first_name}
    response = requests.post(Urls.COURIER_URL, json=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []


def login_courier(login, password):
    return requests.post(Urls.COURIER_LOGIN_URL, json={"login": login, "password": password})


def delete_courier(courier_id):
    return requests.delete(f"{Urls.COURIER_URL}/{courier_id}")


def create_order(payload):
    return requests.post(Urls.ORDERS_URL, json=payload)


