import pytest
import requests
import allure

from ..helpers.email_helpers import generate_random_email
from ..data.auth_data import (
    PASSWORD,
    NAME,
    BASE_URL,
    REQUIRED_FIELDS_MESSAGE,
    USER_EXISTS_MESSAGE
)

@allure.feature("Регистрация пользователя")
class TestUserCreation:
    @allure.title("Успешная регистрация")
    def test_register_unique_user(self):
        with allure.step("Подготовка тестовых данных"):
            email = generate_random_email()
            payload = {
                "email": email,
                "password": PASSWORD,
                "name": NAME
            }

        with allure.step("Отправка запроса на регистрацию"):
            response = requests.post(f"{BASE_URL}/auth/register", json=payload)

        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            assert "accessToken" in response.json()
            assert response.json()["user"]["email"] == email
            assert response.json()["user"]["name"] == NAME

    @allure.title("Регистрация существующего пользователя")
    def test_register_duplicate_user(self):
        with allure.step("Подготовка данных"):
            email = generate_random_email()
            payload = {
                "email": email,
                "password": PASSWORD,
                "name": NAME
            }
            requests.post(f"{BASE_URL}/auth/register", json=payload)

        with allure.step("Повторная регистрация"):
            response = requests.post(f"{BASE_URL}/auth/register", json=payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 403
            assert response.json()["message"] == USER_EXISTS_MESSAGE

    @allure.title("Регистрация без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_register_missing_field(self, missing_field):
        with allure.step("Подготовка данных без поля"):
            payload = {
                "email": generate_random_email(),
                "password": PASSWORD,
                "name": NAME
            }
            del payload[missing_field]

        with allure.step("Отправка запроса"):
            response = requests.post(f"{BASE_URL}/auth/register", json=payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 403
            assert response.json()["message"] == REQUIRED_FIELDS_MESSAGE