import pytest
import requests

from urls import Urls
from data import ORDER_DATA
from helpers import create_order


class TestOrderCreate:
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], None])
    def test_create_order_with_supported_color_options_returns_track(self, color):
        payload = {**ORDER_DATA}
        if color is not None:
            payload["color"] = color
        response = create_order(payload)
        assert response.status_code == 201
        track = response.json().get("track")
        assert isinstance(track, int)
        try:
            requests.put(f"{Urls.ORDERS_URL}/cancel", params={"track": track}, timeout=10)
        except requests.RequestException:
            pass


