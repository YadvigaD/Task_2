import pytest
from helpers.api import Api

@pytest.fixture(scope='session')
def api():
    """API клиент с кэшированием на весь тестовый сеанс"""
    return Api()

@pytest.fixture
def clean_created_user(api):
    created_resources = []

    def _create(token):
        resource = {"token": token}
        created_resources.append(resource)
        return resource

    yield _create

    for res in created_resources:
        api.user_delete(res['token'])

@pytest.fixture
def get_ingredients(api):
    """Получить список ингредиентов из API"""
    response = api.ingridients()
    if response.status_code == 200 and response.json().get('success'):
        ingredients = response.json().get('data', [])
        return [ing['_id'] for ing in ingredients[:3]]
    return []