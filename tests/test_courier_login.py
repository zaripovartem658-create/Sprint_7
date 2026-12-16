import pytest
import requests

from helpers import generate_random_string, login_courier
from urls import Urls


class TestCourierLogin:
    def test_login_existing_courier_returns_id(self, registered_courier):
        response = login_courier(registered_courier["login"], registered_courier["password"])
        assert response.status_code == 200
        assert "id" in response.json()

    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_wrong_login_or_password_returns_error(self, registered_courier, wrong_field):
        login = registered_courier["login"]
        password = registered_courier["password"]
        if wrong_field == "login":
            login = "unknown_" + generate_random_string()
        else:
            password = "wrong_" + generate_random_string()
        response = login_courier(login, password)
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_missing_required_field_returns_error(self, missing_field):
        payload = {"login": generate_random_string(), "password": generate_random_string()}
        payload.pop(missing_field)
        response = requests.post(Urls.COURIER_LOGIN_URL, json=payload)
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"

    def test_nonexistent_courier_returns_error(self):
        response = login_courier("missing_" + generate_random_string(), generate_random_string())
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"



