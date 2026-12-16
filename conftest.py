import pytest

from helpers import delete_courier, login_courier, register_new_courier_and_return_login_password


@pytest.fixture
def registered_courier():
    credentials = register_new_courier_and_return_login_password()
    assert credentials, "Не удалось зарегистрировать тестового курьера"
    login, password, _ = credentials
    login_response = login_courier(login, password)
    assert login_response.status_code == 200
    courier_id = login_response.json()["id"]
    yield {"login": login, "password": password, "id": courier_id}
    delete_courier(courier_id)
