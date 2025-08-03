import uuid


BASE_EMAIL = "test_user_{}@test.com"
PASSWORD = "pas123"
NAME = "User Test"
INVALID_EMAIL = "invalid@test.com"
INVALID_PASSWORD = "invalid_password"

BASE_URL = "https://stellarburgers.nomoreparties.site/api"


def generate_random_email():
    """Генерирует уникальный email для тестов"""
    return f"test_user_{uuid.uuid4().hex[:8]}@test.com"