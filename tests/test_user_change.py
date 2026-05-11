import allure

from helpers.payloads import user

class TestUserChange:

    @allure.title('Обновление профиля пользователя (имя)')
    @allure.description('Изменение имени пользователя с валидным токеном')
    def test_user_change_name(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Обновляем имя
        new_name = 'NewName'
        response = api.user_change(token, name=new_name)
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert response.json()['user']['name'] == new_name

    @allure.title('Обновление профиля пользователя (email)')
    @allure.description('Изменение email пользователя с валидным токеном')
    def test_user_change_email(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Обновляем email
        new_email = user()['email']
        response = api.user_change(token, email=new_email)
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert response.json()['user']['email'] == new_email

    @allure.title('Обновление профиля пользователя (пароль)')
    @allure.description('Изменение пароля пользователя с валидным токеном')
    def test_user_change_password(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Обновляем пароль
        new_password = user()['password']
        response = api.user_change(token, password=new_password)
        assert response.status_code == 200
        assert response.json()['success'] == True

    @allure.title('Обновление всех данных пользователя')
    @allure.description('Одновременное изменение имени, email и пароля')
    def test_user_change_all(self, api, clean_created_user):
        # Создаём пользователя
        payload = user()
        create_response = api.create_user(payload['name'], payload['email'], payload['password'])
        assert create_response.status_code == 200
        token = create_response.json().get('accessToken')
        clean_created_user(token)
        
        # Обновляем все данные
        new_payload = user()
        response = api.user_change(token, name=new_payload['name'], email=new_payload['email'], password=new_payload['password'])
        assert response.status_code == 200
        assert response.json()['success'] == True
        assert response.json()['user']['name'] == new_payload['name']
        assert response.json()['user']['email'] == new_payload['email']

    @allure.title('Обновление пользователя без токена')
    @allure.description('Попытка обновления профиля без авторизации')
    def test_user_change_without_token(self, api):
        response = api.user_change('', name='NewName')
        assert response.status_code in [401, 403]
        assert response.json()['success'] == False

    @allure.title('Обновление с невалидным токеном')
    @allure.description('Попытка обновления профиля с неправильным токеном')
    def test_user_change_invalid_token(self, api):
        response = api.user_change('invalid_token_12345', name='NewName')
        assert response.status_code in [401, 403]
        assert response.json()['success'] == False
