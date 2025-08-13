import requests
import allure
from ..data.auth_data import (
    PASSWORD,
    NAME,
    BASE_URL,
    INVALID_EMAIL,
    INVALID_PASSWORD,
    INVALID_CREDENTIALS_MESSAGE
)
from ..helpers.email_helpers import generate_random_email

@allure.feature("Авторизация пользователя")
class TestUserLogin:
    @allure.title("Успешная авторизация")
    def test_login_success(self):
        with allure.step("Регистрация тестового пользователя"):
            email = generate_random_email()
            requests.post(
                f"{BASE_URL}/auth/register",
                json={"email": email, "password": PASSWORD, "name": NAME}
            )

        with allure.step("Авторизация пользователя"):
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"email": email, "password": PASSWORD}
            )

        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            assert "accessToken" in response.json()
            assert "refreshToken" in response.json()
            assert response.json()["user"]["email"] == email
            assert response.json()["user"]["name"] == NAME

    @allure.title("Авторизация с неверными данными")
    def test_login_invalid_credentials(self):
        with allure.step("Отправка запроса с неверными данными"):
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"email": INVALID_EMAIL, "password": INVALID_PASSWORD}
            )

        with allure.step("Проверка ошибки"):
            assert response.status_code == 401
            assert response.json()["message"] == INVALID_CREDENTIALS_MESSAGE