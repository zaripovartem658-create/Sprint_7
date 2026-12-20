import pytest
import requests

from helpers import cancel_order, delete_courier, login_courier, register_new_courier_and_return_login_password


@pytest.fixture
def courier_cleanup():
    credentials_to_delete = []
    yield credentials_to_delete
    for login, password in credentials_to_delete:
        try:
            login_response = login_courier(login, password)
            if login_response.status_code == 200:
                delete_courier(login_response.json()["id"])
        except requests.RequestException:
            pass


@pytest.fixture
def registered_courier(courier_cleanup):
    credentials = register_new_courier_and_return_login_password()
    login, password, _ = credentials
    courier_cleanup.append((login, password))
    return {"login": login, "password": password}


@pytest.fixture
def order_cleanup():
    tracks_to_cancel = []
    yield tracks_to_cancel
    for track in tracks_to_cancel:
        if track is not None:
            try:
                cancel_order(track)
            except requests.RequestException:
                pass
