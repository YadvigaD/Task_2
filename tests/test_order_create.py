import allure
import requests
import pytest

from helpers.url_constants import URLConstants
from helpers.payloads import color_variants, order

class TestOrderCreate:
    @allure.title('Создание заказа')
    @allure.description('Создание заказа с различными вариантами цветов')
    @pytest.mark.parametrize('color', color_variants)
    def test_order_create(self, color):
        payload = order(color)
        urlConsts = URLConstants()
        url = urlConsts.get_create_order_url()
        with allure.step(f'Запрос к апи: {url} c payload: {payload}'):
            response = requests.post(url, data=payload)
        assert response.status_code == 201 and 'track' in response.json()
