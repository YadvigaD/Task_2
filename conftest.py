import pytest
from helpers.api import Api

@pytest.fixture
def clean_created_user():
    created_resources = []

    def _create(token):
        resource = {"token": token}
        created_resources.append(resource)
        return resource

    yield _create

    api = Api()
    for res in created_resources:
        api.user_delete(res['token'])