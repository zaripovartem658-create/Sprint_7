from helpers import get_orders


class TestOrderList:
    def test_orders_list_is_returned(self):
        response = get_orders()
        assert response.status_code == 200
        assert isinstance(response.json().get("orders"), list)
