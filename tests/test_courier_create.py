import pytest
import requests

from helpers import delete_courier, generate_random_string, login_courier
from urls import Urls


class TestCourierCreate:
    def test_create_courier_returns_ok_true(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string(),
        }
        response = requests.post(Urls.COURIER_URL, json=payload)
        assert response.status_code == 201
        try:
            assert response.json() == {"ok": True}
        finally:
            login_response = login_courier(payload["login"], payload["password"])
            if login_response.status_code == 200:
                delete_courier(login_response.json()["id"])

    def test_cannot_create_duplicate_login(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string(),
        }
        created = requests.post(Urls.COURIER_URL, json=payload)
        assert created.status_code == 201
        try:
            duplicate = requests.post(Urls.COURIER_URL, json=payload)
            assert duplicate.status_code == 409
            assert "Этот логин уже используется" in duplicate.json().get("message", "")
        finally:
            login_response = login_courier(payload["login"], payload["password"])
            if login_response.status_code == 200:
                delete_courier(login_response.json()["id"])

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_required_field_missing_returns_error(self, missing_field):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string(),
        }
        payload.pop(missing_field)
        response = requests.post(Urls.COURIER_URL, json=payload)
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для создания учетной записи"




