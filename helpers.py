import random
import string

import allure
import requests

from urls import Urls


def generate_random_string(length=10):
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))


@allure.step("Создать курьера")
def create_courier(payload):
    return requests.post(Urls.COURIER_URL, json=payload, timeout=10)


@allure.step("Зарегистрировать нового курьера")
def register_new_courier_and_return_login_password():
    """Создаёт уникального курьера; возвращает логин, пароль и имя либо []."""
    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()
    payload = {"login": login, "password": password, "firstName": first_name}
    response = create_courier(payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []


@allure.step("Авторизоваться под курьером")
def login_courier(login, password):
    return requests.post(Urls.COURIER_LOGIN_URL, json={"login": login, "password": password}, timeout=10)


@allure.step("Отправить запрос авторизации")
def login_courier_with_payload(payload):
    return requests.post(Urls.COURIER_LOGIN_URL, json=payload, timeout=10)


@allure.step("Удалить курьера")
def delete_courier(courier_id):
    return requests.delete(f"{Urls.COURIER_URL}/{courier_id}", timeout=10)


@allure.step("Создать заказ")
def create_order(payload):
    return requests.post(Urls.ORDERS_URL, json=payload, timeout=10)


@allure.step("Отменить заказ")
def cancel_order(track):
    return requests.put(f"{Urls.ORDERS_URL}/cancel", params={"track": track}, timeout=10)


@allure.step("Получить список заказов")
def get_orders():
    return requests.get(Urls.ORDERS_URL, timeout=10)


