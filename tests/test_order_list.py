import requests
import allure

from data.data import BASE_URL, GET_ORDERS_ENDPOINT


class TestOrderList:

    @allure.title("Получение списка заказов")
    def test_get_orders(self):

        response = requests.get(
            BASE_URL + GET_ORDERS_ENDPOINT
        )

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)