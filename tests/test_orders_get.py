import allure
import requests

from helpers.url_constants import URLConstants

class TestOrdersGet:
    @allure.title('Получение списка заказов')
    @allure.description('Запрашиваем список заказов без параметров, проверяем код ответа и наличие ключа orders в ответе')
    def test_orders_get(self):
        url = URLConstants().get_orders_list_url()
        with allure.step(f'Запрос к апи: {url}'):
            response = requests.get(url)
        data = response.json()
        assert response.status_code == 200 and 'orders' in data
