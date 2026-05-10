import allure
import requests
import pytest

from helpers.api import Api
from helpers.payloads import user

class TestCourierCreate:
    api = None

    @classmethod
    def setup_class(cls):
        cls.api = Api()

    @allure.title('Создания пользователя')
    @allure.description('Создание пользователя используя случайное значение')
    def test_can_create_user(self, clean_created_user):
        payload = user()
        response = self.api.create_user(payload['name'], payload['email'], payload['password'])
        assert response.status_code == 200
        clean_created_user(response.json().get('accessToken'))
        assert response.json()['success'] == True

    @allure.title('Проверка создания существующего пользователя')
    @allure.description('Используем данные существующего пользователя, пытаемся создать заново')
    def test_create_existing_user(self):
        with allure.step(f'Запрос к апи: {self.url} c payload: {existing_courier}'):
            response = requests.post(self.url, data=existing_courier)
        assert response.status_code == 409 and response.text == '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'

    @allure.title('Cоздания курьера c неполными данными')
    @allure.description('Создание курьера только различными неполными данными: {payload}')
    @pytest.mark.parametrize('payload', incomplete_payload)
    def test_create_courier_wrong_payload(self, payload):
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 400 and response.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'