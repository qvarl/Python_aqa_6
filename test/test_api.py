import pytest
import requests
from data.client import FakeStoreClient

from data.models import UserModel


@pytest.fixture(scope="session")
def api():
    return FakeStoreClient()


def test_get_all_users(api):
    response = api.get_all_users()
    assert response.status_code == 200
    assert response.text != ""
    data = response.json()
    users = [UserModel(**item) for item in data]
    assert len(users) > 0
    assert users[0].id >= 0


def test_get_user(api):
    response = api.get_user(user_id=1)
    assert response.status_code == 200
    assert response.text != ""
    user = UserModel(**response.json())
    assert user.id == 1


def test_create_user(api):
    payload = {'username': 'john_doe', 'email': 'john@example.com', 'password': 'pass123'}
    response = api.create_user(payload)
    assert response.status_code == 201
    assert response.text != ""
    user = UserModel(**response.json())
    assert user.id >= 0
    assert user.username == 'john_doe'
    assert user.email == 'john@example.com'
    assert user.password == "pass123"


def test_update_user(api):
    payload = {'username': 'john_doe_updated', 'email': 'john.updated@exampe.com'}
    response = api.update_user(user_id=1, payload=payload)
    assert response.status_code == 200
    assert response.status_code == 200
    assert response.text != ""
    user = UserModel(**response.json())
    assert user.id == 1
    assert user.username == 'john_doe_updated'
    assert user.email == 'john.updated@exampe.com'


def test_delete_user(api):
    response = api.delete_user(user_id=1)
    assert response.status_code == 200
    assert response.text != ""
    print(response.json())

def test_get_user_empty_response(api):
    response = api.get_user(user_id=14)
    assert response.status_code == 200
    assert response.json() is None

def test_not_found_404(api):
    response = api.get_nonexistent_page()
    assert response.status_code == 404
