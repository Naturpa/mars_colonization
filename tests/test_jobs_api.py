import pytest
import json
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_get_all_jobs(client):
    """Тест получения всех работ"""
    response = client.get('/api/jobs')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert 'jobs' in data
    assert 'total' in data


def test_get_single_job(client):
    """Корректное получение одной работы"""
    response = client.get('/api/jobs/1')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert 'job' in data
    assert data['job']['id'] == 1


def test_get_job_invalid_id(client):
    """Ошибочный запрос - неверный ID"""
    response = client.get('/api/jobs/999')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert data['success'] == False
    assert 'error' in data


def test_create_job_valid(client):
    """Корректное создание работы"""
    job_data = {
        'team_leader': 1,
        'job': 'Test job',
        'work_size': 10,
        'collaborators': '2, 3'
    }
    response = client.post('/api/jobs',
                           json=job_data,
                           content_type='application/json')
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['job']['job'] == 'Test job'


def test_create_job_duplicate_id(client):
    """Некорректное создание - дублирование ID"""
    job_data = {
        'id': 1,  # Уже существует
        'team_leader': 1,
        'job': 'Duplicate job',
        'work_size': 5
    }
    response = client.post('/api/jobs', json=job_data)
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] == False
    assert 'Id already exists' in data['error']


def test_create_job_missing_fields(client):
    """Некорректное создание - отсутствуют обязательные поля"""
    # Отсутствует work_size
    job_data = {
        'team_leader': 1,
        'job': 'Incomplete job'
    }
    response = client.post('/api/jobs', json=job_data)
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] == False
    assert 'Missing required field' in data['error']


def test_update_job_valid(client):
    """Корректное обновление работы"""
    update_data = {
        'job': 'Updated job',
        'work_size': 20,
        'is_finished': True
    }
    response = client.put('/api/jobs/1', json=update_data)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] == True
    assert data['job']['job'] == 'Updated job'


def test_delete_job_valid(client):
    """Корректное удаление работы"""
    # Сначала создаем работу для удаления
    job_data = {
        'team_leader': 1,
        'job': 'Job to delete',
        'work_size': 5
    }
    create_response = client.post('/api/jobs', json=job_data)
    create_data = json.loads(create_response.data)
    job_id = create_data['job']['id']

    # Удаляем
    delete_response = client.delete(f'/api/jobs/{job_id}')
    assert delete_response.status_code == 200

    # Проверяем, что работа удалена
    get_response = client.get(f'/api/jobs/{job_id}')
    assert get_response.status_code == 404