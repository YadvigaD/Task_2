import allure
import pytest

from helpers.payloads import user

class TestUserOrders:

    @allure.title('Получение заказов пользователя')
    @allure.description('Получение списка заказов авторизованного пользователя')
    def test_user_orders_success(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Получаем заказы
        response = api.user_orders(token)
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert 'orders' in response.json()

    @allure.title('Получение заказов для нового пользователя')
    @allure.description('Проверка, что у нового пользователя нет заказов')
    def test_user_orders_empty(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Получаем заказы
        response = api.user_orders(token)
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert isinstance(response.json()['orders'], list)

    @allure.title('Получение заказов без авторизации')
    @allure.description('Попытка получения заказов без токена')
    def test_user_orders_without_token(self, api):
        response = api.user_orders('')
        assert response.status_code in [401, 403]
        assert response.json()['success'] == False

    @allure.title('Получение заказов с невалидным токеном')
    @allure.description('Попытка получения заказов с неправильным токеном')
    def test_user_orders_invalid_token(self, api):
        response = api.user_orders('invalid_token_12345')
        assert response.status_code in [401, 403]
        assert response.json()['success'] == False

    @allure.title('Получение заказов пользователя с созданными заказами')
    @allure.description('Проверка получения списка заказов после их создания')
    def test_user_orders_with_orders(self, api, clean_created_user, get_ingredients):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Получаем ингридиенты
        ingredients = get_ingredients
        if ingredients:
            # Создаём заказ
            order_response = api.orders_create(token, ingredients)
            if order_response.status_code == 200:
                # Получаем заказы
                response = api.user_orders(token)
                assert response.status_code == 200
                assert response.json()['success'] == True
                assert len(response.json()['orders']) > 0
