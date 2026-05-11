import allure
import pytest

from helpers.payloads import user

class TestOrderCreate:

    @allure.title('Создание заказа с валидными ингридиентами')
    @allure.description('Успешное создание заказа с корректным токеном и ингридиентами')
    def test_order_create_success(self, api, clean_created_user, get_ingredients):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Получаем ингридиенты
        ingredients = get_ingredients
        if not ingredients:
            pytest.skip("Не удалось получить список ингридиентов")
        
        # Создаём заказ
        response = api.orders_create(token, ingredients)
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert 'order' in response.json()
        assert response.json()['order'].get('number') is not None

    @allure.title('Создание заказа без ингридиентов')
    @allure.description('Попытка создания заказа с пустым списком ингридиентов')
    def test_order_create_empty_ingredients(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Создаём заказ с пустым списком
        response = api.orders_create(token, [])
        assert response.status_code == 400
        assert response.json()['success'] == False

    @allure.title('Создание заказа без авторизации')
    @allure.description('Попытка создания заказа без токена')
    def test_order_create_without_token(self, api, get_ingredients):
        ingredients = get_ingredients
        if not ingredients:
            pytest.skip("Не удалось получить список ингридиентов")
        
        response = api.orders_create('', ingredients)
        # API позволяет создавать заказы без токена
        assert response.status_code == 200
        assert response.json()['success'] == True

    @allure.title('Создание заказа с невалидным токеном')
    @allure.description('Попытка создания заказа с неправильным токеном')
    def test_order_create_invalid_token(self, api, get_ingredients):
        ingredients = get_ingredients
        if not ingredients:
            pytest.skip("Не удалось получить список ингридиентов")
        
        response = api.orders_create('invalid_token_12345', ingredients)
        assert response.status_code in [401, 403]
        assert response.json()['success'] == False

    @allure.title('Создание заказа с невалидными ингридиентами')
    @allure.description('Попытка создания заказа с несуществующими ID ингридиентов')
    def test_order_create_invalid_ingredients(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Создаём заказ с невалидными ингридиентами
        response = api.orders_create(token, ['invalid_id_1', 'invalid_id_2'])
        assert response.status_code == 400
        assert response.json()['success'] == False
