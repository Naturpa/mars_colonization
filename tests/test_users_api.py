import pytest
import json
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_all_users(client):
    """Получение всех пользователей"""
    response = client.get('/api/users')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert 'users' in data
    assert len(data['users']) >= 6

def test_get_single_user(client):
    """Получение одного пользователя"""
    response = client.get('/api/users/1')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert 'user' in data
    assert data['user']['id'] == 1

def test_create_user_valid(client):
    """Корректное создание пользователя"""
    user_data = {
        'surname': 'Test',
        'name': 'User',
        'email': 'test_new@example.com',
        'password': 'secure123',
        'age': 30,
        'city_from': 'Moscow'
    }
    response = client.post('/api/users', json=user_data)
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['user']['email'] == 'test_new@example.com'

def test_create_user_duplicate_email(client):
    """Создание пользователя с существующим email"""
    user_data = {
        'surname': 'Duplicate',
        'name': 'User',
        'email': 'scott_chief@mars.org',  # Уже существует
        'password': 'test123'
    }
    response = client.post('/api/users', json=user_data)
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] == False
    assert 'Email already exists' in data['error']

def test_update_user_city(client):
    """Обновление города пользователя (задание №5)"""
    update_data = {
        'city_from': 'New York, USA'
    }
    response = client.put('/api/users/1', json=update_data)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['user']['city_from'] == 'New York, USA'