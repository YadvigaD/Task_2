import allure
import pytest

from helpers.payloads import user

class TestUserCreate:
    @allure.title('Создание пользователя')
    @allure.description('Создание пользователя используя случайное значение')
    def test_can_create_user(self, api, clean_created_user):
        payload = user()
        response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert response.status_code == 200
        assert response.json()['success'] == True
        token = response.json().get('accessToken')
        assert token is not None
        clean_created_user(token)

    @allure.title('Проверка создания существующего пользователя')
    @allure.description('Используем данные существующего пользователя, пытаемся создать заново')
    def test_create_existing_user(self, api, clean_created_user):
        payload = user()
        # Создаём первого пользователя
        response1 = api.create_user(payload['name'], payload['email'], payload['password'])
        assert response1.status_code == 200
        token = response1.json().get('accessToken')
        clean_created_user(token)
        
        # Пытаемся создать с теми же данными
        response2 = api.create_user(payload['name'], payload['email'], payload['password'])
        assert response2.status_code == 403
        assert response2.json()['success'] == False

    @allure.title('Создание пользователя с неполными данными')
    @allure.description('Создание пользователя только с неполными данными')
    @pytest.mark.parametrize('payload', [
        {'name': 'Test', 'email': 'test@test.com'},
        {'name': 'Test', 'password': 'password'},
        {'email': 'test@test.com', 'password': 'password'},
        {'name': ''},
        {'email': ''},
        {'password': ''}
    ])
    def test_create_user_wrong_payload(self, api, payload):
        response = api.create_user(
            name=payload.get('name', ''),
            email=payload.get('email', ''),
            password=payload.get('password', '')
        )
        assert response.status_code == 403
        assert response.json()['success'] == False