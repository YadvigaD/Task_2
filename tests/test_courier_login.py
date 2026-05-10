import allure
import requests

from helpers.url_constants import URLConstants
from helpers.payloads import existing_courier, courier

class TestCourierLogin:
    url = None

    @classmethod
    def setup_class(cls):
        urlConst = URLConstants()
        cls.url = urlConst.get_courier_login_url()

    @allure.title('Логин курьера')
    @allure.description('Используем существующего курьера, проверяем логин и совпадение id')
    def test_courier_login(self):
        payload = {
            "login": existing_courier['login'],
            "password": existing_courier['password']
        }
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 200 and response.json()['id'] == existing_courier['id']

    @allure.title('Логин курьера неполными данными')
    @allure.description('Используем неполный payload для проверки негативного сценария')
    def test_courier_login_incomplete_payload(self):
        payload = { "login": "somename", "password": "" }
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 400 and response.text == '{"code":400,"message":"Недостаточно данных для входа"}'


    @allure.title('Логин курьера некорректные данные')
    @allure.description('Используем некоректный пароль в payload для проверки негативного сценария')
    def test_courier_login_incorrect_payload(self):
        payload = {
            "login": existing_courier['login'],
            "password": existing_courier['password'] + 'asdsad'
        }
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 404 and response.text == '{"code":404,"message":"Учетная запись не найдена"}'

    @allure.title('Логин несуществующего курьера')
    @allure.description('Используем случайного курьера для проверки')
    def test_courier_login_unexisted(self):
        test_courier = courier()
        payload = {
            "login": test_courier['login'],
            "password": test_courier['password']
        }
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 404 and response.text == '{"code":404,"message":"Учетная запись не найдена"}'