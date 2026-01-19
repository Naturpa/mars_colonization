"""
Blueprint API для работы с заданиями (Jobs)
Упрощенная версия без зависимостей от моделей
"""
from flask import Blueprint, request, jsonify
from datetime import datetime

jobs_api_blueprint = Blueprint('jobs_api', __name__)

# Простое хранилище в памяти
jobs_store = {}
next_job_id = 3


def init_jobs_data():
    """Инициализация тестовых данных работ"""
    global jobs_store, next_job_id
    jobs_store = {
        1: {
            'id': 1,
            'team_leader': 1,
            'job': 'deployment of residential modules 1 and 2',
            'work_size': 15,
            'collaborators': '2, 3',
            'start_date': datetime.now().isoformat(),
            'is_finished': False
        },
        2: {
            'id': 2,
            'team_leader': 2,
            'job': 'installation of oxygen generators',
            'work_size': 8,
            'collaborators': '3, 4',
            'start_date': datetime.now().isoformat(),
            'is_finished': True
        },
        3: {
            'id': 3,
            'team_leader': 3,
            'job': 'soil sample analysis from region Alpha',
            'work_size': 20,
            'collaborators': '5, 6',
            'start_date': datetime.now().isoformat(),
            'is_finished': False
        }
    }
    next_job_id = 4


# Инициализация данных при импорте
init_jobs_data()


@jobs_api_blueprint.route('/jobs', methods=['GET'])
def get_jobs():
    """Получение всех работ"""
    return jsonify({
        'success': True,
        'jobs': list(jobs_store.values()),
        'total': len(jobs_store)
    })


@jobs_api_blueprint.route('/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """Получение одной работы по ID"""
    job = jobs_store.get(job_id)
    if not job:
        return jsonify({
            'success': False,
            'error': 'Job not found'
        }), 404

    return jsonify({
        'success': True,
        'job': job
    })


@jobs_api_blueprint.route('/jobs', methods=['POST'])
def create_job():
    """Создание новой работы"""
    global next_job_id

    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400

    # Проверка обязательных полей
    required_fields = ['team_leader', 'job', 'work_size']
    for field in required_fields:
        if field not in data:
            return jsonify({
                'success': False,
                'error': f'Missing required field: {field}'
            }), 400

    # Проверка существования ID
    if 'id' in data:
        if data['id'] in jobs_store:
            return jsonify({
                'success': False,
                'error': 'Id already exists'
            }), 400
        job_id = data['id']
    else:
        job_id = next_job_id
        next_job_id += 1

    # Создание новой работы
    job = {
        'id': job_id,
        'team_leader': data['team_leader'],
        'job': data['job'],
        'work_size': data['work_size'],
        'collaborators': data.get('collaborators', ''),
        'start_date': data.get('start_date', datetime.now().isoformat()),
        'end_date': data.get('end_date'),
        'is_finished': data.get('is_finished', False)
    }

    jobs_store[job_id] = job

    return jsonify({
        'success': True,
        'message': 'Job created successfully',
        'job': job,
        'id': job_id
    }), 201


@jobs_api_blueprint.route('/jobs/<int:job_id>', methods=['PUT'])
def update_job(job_id):
    """Обновление существующей работы"""
    if job_id not in jobs_store:
        return jsonify({
            'success': False,
            'error': 'Job not found'
        }), 404

    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400

    # Обновление полей
    job = jobs_store[job_id]
    updatable_fields = ['team_leader', 'job', 'work_size', 'collaborators',
                        'start_date', 'end_date', 'is_finished']

    for field in updatable_fields:
        if field in data:
            job[field] = data[field]

    return jsonify({
        'success': True,
        'message': 'Job updated successfully',
        'job': job
    })


@jobs_api_blueprint.route('/jobs/<int:job_id>', methods=['DELETE'])
def delete_job(job_id):
    """Удаление работы"""
    if job_id not in jobs_store:
        return jsonify({
            'success': False,
            'error': 'Job not found'
        }), 404

    deleted_job = jobs_store.pop(job_id)

    return jsonify({
        'success': True,
        'message': 'Job deleted successfully',
        'job': deleted_job
    })