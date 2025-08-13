import requests
import allure
from ..data.auth_data import BASE_URL, UNAUTHORIZED_MESSAGE

@allure.feature("Получение заказов пользователя")
class TestUserOrders:
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_with_auth(self, auth_user_with_order):
        with allure.step("Запрашиваем список заказов"):
            response = requests.get(
                f"{BASE_URL}/orders",
                headers={"Authorization": f"Bearer {auth_user_with_order['token']}"}
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert "orders" in response.json()

    @allure.title("Попытка получения заказов без авторизации")
    def test_get_orders_without_auth(self):
        with allure.step("Запрашиваем список заказов без авторизации"):
            response = requests.get(f"{BASE_URL}/orders")

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 401
            assert response.json()["message"] == UNAUTHORIZED_MESSAGE