import requests

from urls import Urls

class TestOrderList:
    def test_orders_list_is_returned(self):
        response = requests.get(Urls.ORDERS_URL)
        assert response.status_code == 200
        assert isinstance(response.json().get("orders"), list)


