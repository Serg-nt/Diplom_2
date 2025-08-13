import pytest
import requests
import allure
from ..data.auth_data import (
    PASSWORD,
    NAME,
    BASE_URL,
    EMAIL_ALREADY_EXISTS_MESSAGE
)
from ..helpers.email_helpers import generate_random_email

@allure.feature("Обновление данных пользователя")
class TestUserUpdate:
    @allure.title("Обновление email авторизованного пользователя")
    def test_update_email_with_auth(self, registered_user):
        with allure.step("Генерируем новый email"):
            new_email = generate_random_email()

        with allure.step("Отправляем запрос на обновление"):
            response = requests.patch(
                f"{BASE_URL}/auth/user",
                headers={"Authorization": f"Bearer {registered_user['token']}"},
                json={"email": new_email}
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == new_email
            assert response.json()["user"]["name"] == NAME

    @allure.title("Обновление имени пользователя")
    def test_update_name_with_auth(self, registered_user):
        with allure.step("Подготавливаем новое имя"):
            new_name = "Updated Name"

        with allure.step("Отправляем запрос на обновление"):
            response = requests.patch(
                f"{BASE_URL}/auth/user",
                headers={"Authorization": f"Bearer {registered_user['token']}"},
                json={"name": new_name}
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 200
            assert response.json()["user"]["name"] == new_name
            assert response.json()["user"]["email"] == registered_user["email"]

    @allure.title("Обновление пароля пользователя")
    def test_update_password_with_auth(self, registered_user):
        with allure.step("Подготавливаем новый пароль"):
            new_password = "NewPassword123"

        with allure.step("Отправляем запрос на обновление"):
            response = requests.patch(
                f"{BASE_URL}/auth/user",
                headers={"Authorization": f"Bearer {registered_user['token']}"},
                json={"password": new_password}
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 200
            assert response.json()["success"] is True

    @allure.title("Попытка обновления на существующий email")
    def test_update_to_existing_email(self, registered_user):
        with allure.step("Создаем второго пользователя"):
            second_user_email = generate_random_email()
            requests.post(
                f"{BASE_URL}/auth/register",
                json={"email": second_user_email, "password": PASSWORD, "name": NAME}
            )

        with allure.step("Пробуем изменить email на существующий"):
            response = requests.patch(
                f"{BASE_URL}/auth/user",
                headers={"Authorization": f"Bearer {registered_user['token']}"},
                json={"email": second_user_email}
            )

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 403
            assert EMAIL_ALREADY_EXISTS_MESSAGE in response.json()["message"]