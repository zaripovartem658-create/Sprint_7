import pytest

from helpers import create_courier, generate_random_string


class TestCourierCreate:
    def test_create_courier_returns_ok_true(self, courier_cleanup):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string(),
        }
        courier_cleanup.append((payload["login"], payload["password"]))
        response = create_courier(payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    def test_cannot_create_duplicate_login(self, registered_courier):
        payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
            "firstName": generate_random_string(),
        }
        response = create_courier(payload)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json().get("message", "")

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_required_field_missing_returns_error(self, missing_field):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string(),
        }
        payload.pop(missing_field)
        response = create_courier(payload)
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для создания учетной записи"
