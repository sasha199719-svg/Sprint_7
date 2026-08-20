import pytest
import requests

from data.data import (BASE_URL, CREATE_COURIER_ENDPOINT, LOGIN_COURIER_ENDPOINT, DELETE_COURIER_ENDPOINT)
from helpers.helpers import generate_courier_data

@pytest.fixture
def courier_data():
    return generate_courier_data()

@pytest.fixture
def courier(courier_data):
    response = requests.post(
        BASE_URL + CREATE_COURIER_ENDPOINT,
        json=courier_data
    )

    courier_id = requests.post(
        BASE_URL + LOGIN_COURIER_ENDPOINT,
        json={
            "login": courier_data["login"],
            "password": courier_data["password"]
        }
    ).json()["id"]

    yield courier_data

    requests.delete(
        BASE_URL + DELETE_COURIER_ENDPOINT + str(courier_id)
    )

@pytest.fixture
def created_courier():
    created_couriers = []

    yield created_couriers

    for courier_data in created_couriers:
        login_response = requests.post(
            BASE_URL + LOGIN_COURIER_ENDPOINT,
            json={
                "login": courier_data["login"],
                "password": courier_data["password"]
            }
        )

        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]

            requests.delete(
                BASE_URL + DELETE_COURIER_ENDPOINT + str(courier_id)
            )