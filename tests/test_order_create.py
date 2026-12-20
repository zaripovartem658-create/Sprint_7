import pytest

from data import ORDER_DATA, ORDER_DATA_BLACK, ORDER_DATA_BOTH_COLORS, ORDER_DATA_GREY
from helpers import create_order


class TestOrderCreate:
    @pytest.mark.parametrize("payload", [ORDER_DATA_BLACK, ORDER_DATA_GREY, ORDER_DATA_BOTH_COLORS, ORDER_DATA])
    def test_create_order_returns_track(self, payload, order_cleanup):
        response = create_order(payload)
        order_cleanup.append(response.json().get("track"))
        assert response.status_code == 201
        assert isinstance(response.json().get("track"), int)
