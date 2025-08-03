import pytest
import requests
import allure
from .data.auth_data import PASSWORD, NAME, BASE_URL, generate_random_email

@pytest.fixture
def registered_user():
    """Фикстура для зарегистрированного пользователя"""
    with allure.step("Регистрируем нового пользователя"):
        email = generate_random_email()
        payload = {
            "email": email,
            "password": PASSWORD,
            "name": NAME
        }
        response = requests.post(f"{BASE_URL}/auth/register", json=payload)
        token = response.json().get("accessToken", "").split()[-1]

    yield {
        "email": email,
        "token": token,
        "original_data": payload
    }

    with allure.step("Удаляем тестового пользователя"):
        requests.delete(
            f"{BASE_URL}/auth/user",
            headers={"Authorization": f"Bearer {token}"}
        )

@pytest.fixture
def auth_user():
    """Фикстура для авторизованного пользователя"""
    with allure.step("Регистрируем и авторизуем пользователя"):
        email = generate_random_email()
        requests.post(
            f"{BASE_URL}/auth/register",
            json={"email": email, "password": PASSWORD, "name": NAME}
        )
        login_resp = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": email, "password": PASSWORD}
        )
        token = login_resp.json()["accessToken"].split()[-1]

    yield {
        "token": token,
        "email": email
    }

    with allure.step("Удаляем тестового пользователя"):
        requests.delete(
            f"{BASE_URL}/auth/user",
            headers={"Authorization": f"Bearer {token}"}
        )

@pytest.fixture
def auth_user_with_order(auth_user):
    """Фикстура для пользователя с заказом"""
    with allure.step("Создаем заказ для пользователя"):
        requests.post(
            f"{BASE_URL}/orders",
            headers={"Authorization": f"Bearer {auth_user['token']}"},
            json={"ingredients": ["60d3b41abdacab0026a733c6"]}
        )
    yield auth_user