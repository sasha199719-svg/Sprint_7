import pytest
import requests

from data.data import BASE_URL, CREATE_COURIER_ENDPOINT
from helpers.helpers import generate_courier_data


@pytest.fixture
def courier():
    courier_data = generate_courier_data()

    response = requests.post(
        BASE_URL + CREATE_COURIER_ENDPOINT,
        json=courier_data
    )

    assert response.status_code == 201

    yield courier_data