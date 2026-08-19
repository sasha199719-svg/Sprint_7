import pytest
import requests
import allure

from data.data import BASE_URL, CREATE_ORDER_ENDPOINT


ORDER_DATA = [
    {
        "firstName": "Александр",
        "lastName": "Белоусов",
        "address": "Москва, улица Тестовая, 1",
        "metroStation": 4,
        "phone": "+79991234567",
        "rentTime": 1,
        "deliveryDate": "2026-08-25",
        "comment": "Позвонить заранее",
        "color": ["BLACK"]
    },
    {
        "firstName": "Александр",
        "lastName": "Белоусов",
        "address": "Москва, улица Тестовая, 2",
        "metroStation": 4,
        "phone": "+79991234568",
        "rentTime": 1,
        "deliveryDate": "2026-08-25",
        "comment": "Оставить у двери",
        "color": ["GREY"]
    },
    {
        "firstName": "Александр",
        "lastName": "Белоусов",
        "address": "Москва, улица Тестовая, 3",
        "metroStation": 4,
        "phone": "+79991234569",
        "rentTime": 1,
        "deliveryDate": "2026-08-25",
        "comment": "Позвонить заранее",
        "color": ["BLACK", "GREY"]
    },
    {
        "firstName": "Александр",
        "lastName": "Белоусов",
        "address": "Москва, улица Тестовая, 4",
        "metroStation": 4,
        "phone": "+79991234570",
        "rentTime": 1,
        "deliveryDate": "2026-08-25",
        "comment": "Без цвета",
        "color": []
    }
]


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