import pytest

from helpers import generate_random_string, login_courier, login_courier_with_payload


class TestCourierLogin:
    def test_login_existing_courier_returns_id(self, registered_courier):
        response = login_courier(registered_courier["login"], registered_courier["password"])
        assert response.status_code == 200
        assert "id" in response.json()

    def test_login_with_wrong_login_returns_error(self, registered_courier):
        response = login_courier("unknown_" + generate_random_string(), registered_courier["password"])
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

    def test_login_with_wrong_password_returns_error(self, registered_courier):
        response = login_courier(registered_courier["login"], "wrong_" + generate_random_string())
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_missing_required_field_returns_error(self, missing_field):
        payload = {"login": generate_random_string(), "password": generate_random_string()}
        payload.pop(missing_field)
        response = login_courier_with_payload(payload)
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"

    def test_nonexistent_courier_returns_error(self):
        response = login_courier("missing_" + generate_random_string(), generate_random_string())
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"
