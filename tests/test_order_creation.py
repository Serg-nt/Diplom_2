import requests
import allure
from ..data.auth_data import BASE_URL, INGREDIENTS_REQUIRED_MESSAGE

@allure.feature("Создание заказов")
class TestOrderCreation:
    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    def test_create_order_with_auth_and_valid_ingredients(self, auth_user):
        with allure.step("Получаем список ингредиентов"):
            ingredients_resp = requests.get(f"{BASE_URL}/ingredients")
            valid_ingredients = [ingredient["_id"] for ingredient in ingredients_resp.json()["data"]]
            test_ingredients = valid_ingredients[:2]

        with allure.step("Создаем заказ"):
            response = requests.post(
                f"{BASE_URL}/orders",
                headers={"Authorization": f"Bearer {auth_user['token']}"},
                json={"ingredients": test_ingredients}
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert "name" in response.json()
            assert "order" in response.json()
            assert "number" in response.json()["order"]

    @allure.title("Создание заказа без авторизации с валидными ингредиентами")
    def test_create_order_without_auth_with_valid_ingredients(self):
        with allure.step("Получаем список ингредиентов"):
            ingredients_resp = requests.get(f"{BASE_URL}/ingredients")
            valid_ingredients = [ingredient["_id"] for ingredient in ingredients_resp.json()["data"]]
            test_ingredients = valid_ingredients[:2]

        with allure.step("Создаем заказ без авторизации"):
            response = requests.post(
                f"{BASE_URL}/orders",
                json={"ingredients": test_ingredients}
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 200
            assert response.json()["success"] is True

    @allure.title("Попытка создания заказа без ингредиентов")
    def test_create_order_without_ingredients(self, auth_user):
        with allure.step("Создаем заказ без ингредиентов"):
            response = requests.post(
                f"{BASE_URL}/orders",
                headers={"Authorization": f"Bearer {auth_user['token']}"},
                json={}
            )

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 400
            assert INGREDIENTS_REQUIRED_MESSAGE in response.json()["message"]

    @allure.title("Попытка создания заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredients(self, auth_user):
        with allure.step("Создаем заказ с невалидными ингредиентами"):
            response = requests.post(
                f"{BASE_URL}/orders",
                headers={"Authorization": f"Bearer {auth_user['token']}"},
                json={"ingredients": ["invalid_hash_123", "another_invalid"]}
            )

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 500