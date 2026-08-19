import requests
import allure

from data.data import BASE_URL, CREATE_COURIER_ENDPOINT
from helpers.helpers import generate_courier_data

class TestCreateCourier:

    @allure.title("Создание нового курьера")
    @allure.description("Проверка успешного создания нового курьера")
    def test_create_courier(self):
        courier_data = generate_courier_data()

        with allure.step("Отправить запрос на создание курьера"):
            response = requests.post(BASE_URL + CREATE_COURIER_ENDPOINT,json=courier_data)

        with allure.step("Проверить статус ответа"):
            assert response.status_code == 201

        with allure.step("Проверить тело ответа"):
            assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании курьера без логина")
    def test_create_courier_without_login(self):
        courier_data = generate_courier_data()
        courier_data.pop("login")

        with allure.step("Отправить запрос без поля login"):
            response = requests.post(BASE_URL + CREATE_COURIER_ENDPOINT,json=courier_data)

        with allure.step("Проверить статус ответа"):
            assert response.status_code == 400

    @allure.title("Ошибка при создании курьера без пароля")
    def test_create_courier_without_password(self):
        courier_data = generate_courier_data()
        courier_data.pop("password")

        with allure.step("Отправить запрос без поля password"):
            response = requests.post(BASE_URL + CREATE_COURIER_ENDPOINT,json=courier_data)

        with allure.step("Проверить статус ответа"):
            assert response.status_code == 400

    @allure.title("Создание курьера без имени")
    def test_create_courier_without_first_name(self):
        courier_data = generate_courier_data()
        courier_data.pop("firstName")

        with allure.step("Отправить запрос без поля firstName"):
            response = requests.post(BASE_URL + CREATE_COURIER_ENDPOINT,json=courier_data)

        with allure.step("Проверить успешное создание курьера"):
            assert response.status_code == 201

        with allure.step("Проверить тело ответа"):
            assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании курьера с существующим логином")
    def test_create_duplicate_courier(self):
        courier_data = generate_courier_data()

        with allure.step("Создать первого курьера"):
            first_response = requests.post(BASE_URL + CREATE_COURIER_ENDPOINT,json=courier_data)

        assert first_response.status_code == 201

        with allure.step("Повторно отправить запрос с тем же логином"):
            second_response = requests.post(BASE_URL + CREATE_COURIER_ENDPOINT,json=courier_data)

        with allure.step("Проверить ошибку при повторной регистрации"):
            assert second_response.status_code == 409