import pytest
import requests
import allure

from data.data import BASE_URL, CREATE_ORDER_ENDPOINT
from data.order_data import ORDER_DATA


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_create_order(self, order_data):

        response = requests.post(
            BASE_URL + CREATE_ORDER_ENDPOINT,
            json=order_data
        )

        assert response.status_code == 201
        assert "track" in response.json()