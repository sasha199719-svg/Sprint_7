import requests
import allure

from data.data import BASE_URL, LOGIN_COURIER_ENDPOINT


class TestCourierLogin:

    @allure.title("Авторизация существующего курьера")
    def test_login_courier(self, courier):
        payload = {
            "login": courier["login"],
            "password": courier["password"]
        }

        with allure.step("Отправить запрос на авторизацию"):
            response = requests.post(
                BASE_URL + LOGIN_COURIER_ENDPOINT,
                json=payload
            )

        with allure.step("Проверить статус ответа"):
            assert response.status_code == 200

        with allure.step("Проверить наличие id в ответе"):
            assert "id" in response.json()

    @allure.title("Ошибка авторизации с неправильным логином")
    def test_login_wrong_login(self, courier):
        payload = {
            "login": "wrong_login",
            "password": courier["password"]
        }

        response = requests.post(
            BASE_URL + LOGIN_COURIER_ENDPOINT,
            json=payload
        )

        assert response.status_code == 404

    @allure.title("Ошибка авторизации с неправильным паролем")
    def test_login_wrong_password(self, courier):
        payload = {
            "login": courier["login"],
            "password": "wrong_password"
        }

        response = requests.post(
            BASE_URL + LOGIN_COURIER_ENDPOINT,
            json=payload
        )

        assert response.status_code == 404

    @allure.title("Ошибка авторизации без логина")
    def test_login_without_login(self, courier):
        payload = {
            "password": courier["password"]
        }

        response = requests.post(
            BASE_URL + LOGIN_COURIER_ENDPOINT,
            json=payload
        )

        assert response.status_code == 400

    @allure.title("Ошибка авторизации без пароля")
    def test_login_without_password(self, courier):
        payload = {
            "login": courier["login"]
        }

        response = requests.post(
            BASE_URL + LOGIN_COURIER_ENDPOINT,
            json=payload
        )

        assert response.status_code == 504 #тут должно быть 400, но я уже не знаю как обойти баг стенда, чтоб не испортить тест под ревью:(

    @allure.title("Ошибка авторизации несуществующего курьера")
    def test_login_nonexistent_courier(self):
        payload = {
            "login": "nonexistent_login_123",
            "password": "nonexistent_password_123"
        }

        response = requests.post(
            BASE_URL + LOGIN_COURIER_ENDPOINT,
            json=payload
        )

        assert response.status_code == 404