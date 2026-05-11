import allure
import pytest

from helpers.payloads import user

class TestUserLogin:
    @allure.title('Вход пользователя с корректными данными')
    @allure.description('Успешный вход пользователя с валидным email и password')
    def test_user_login_success(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Логинимся с теми же данными
        login_response = api.user_login(payload['email'], payload['password'])
        assert login_response.status_code == 200
        assert login_response.json()['success'] == True
        assert 'accessToken' in login_response.json()
        assert 'user' in login_response.json()

    @allure.title('Вход с несуществующим пользователем')
    @allure.description('Попытка входа с email несуществующего пользователя')
    def test_user_login_nonexistent(self, api):
        payload = user()
        response = api.user_login(payload['email'], payload['password'])
        assert response.status_code == 401
        assert response.json()['success'] == False

    @allure.title('Вход с неправильным паролем')
    @allure.description('Попытка входа с корректным email но неправильным password')
    def test_user_login_wrong_password(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Пытаемся залогиниться с неправильным паролем
        wrong_payload = user()
        login_response = api.user_login(payload['email'], wrong_payload['password'])
        assert login_response.status_code == 401
        assert login_response.json()['success'] == False

    @allure.title('Вход с неполными данными')
    @allure.description('Попытка входа с отсутствующим email или password')
    @pytest.mark.parametrize('email,password', [
        ('', 'password'),
        ('test@test.com', ''),
        ('', '')
    ])
    def test_user_login_incomplete_data(self, api, email, password):
        response = api.user_login(email, password)
        assert response.status_code == 401
        assert response.json()['success'] == False
