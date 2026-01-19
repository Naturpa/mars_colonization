"""
Blueprint API для работы с пользователями (Users)
Упрощенная версия без зависимостей от моделей
"""
from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from datetime import datetime

users_api_blueprint = Blueprint('users_api', __name__)

# Простое хранилище в памяти
users_store = {}
next_user_id = 7


def init_users_data():
    """Инициализация тестовых данных пользователей"""
    global users_store, next_user_id
    users_store = {
        1: {
            'id': 1,
            'surname': 'Scott',
            'name': 'Ridley',
            'age': 21,
            'position': 'captain',
            'speciality': 'research engineer',
            'address': 'module_1',
            'email': 'scott_chief@mars.org',
            'hashed_password': generate_password_hash('password1'),
            'city_from': 'Houston, Texas',
            'modified_date': datetime.now().isoformat()
        },
        2: {
            'id': 2,
            'surname': 'Weir',
            'name': 'Mark',
            'age': 35,
            'position': 'chief engineer',
            'speciality': 'mechanical engineer',
            'address': 'module_2',
            'email': 'weir@mars.org',
            'hashed_password': generate_password_hash('password2'),
            'city_from': 'Chicago, Illinois',
            'modified_date': datetime.now().isoformat()
        },
        3: {
            'id': 3,
            'surname': 'Johanssen',
            'name': 'Beth',
            'age': 29,
            'position': 'senior researcher',
            'speciality': 'exobiologist',
            'address': 'module_3',
            'email': 'johanssen@mars.org',
            'hashed_password': generate_password_hash('password3'),
            'city_from': 'Boston, Massachusetts',
            'modified_date': datetime.now().isoformat()
        },
        4: {
            'id': 4,
            'surname': 'Martinez',
            'name': 'Rick',
            'age': 32,
            'position': 'pilot',
            'speciality': 'astronaut',
            'address': 'module_1',
            'email': 'martinez@mars.org',
            'hashed_password': generate_password_hash('password4'),
            'city_from': 'Los Angeles, California',
            'modified_date': datetime.now().isoformat()
        },
        5: {
            'id': 5,
            'surname': 'Vogel',
            'name': 'Alex',
            'age': 28,
            'position': 'chemist',
            'speciality': 'chemical engineer',
            'address': 'module_2',
            'email': 'vogel@mars.org',
            'hashed_password': generate_password_hash('password5'),
            'city_from': 'Berlin, Germany',
            'modified_date': datetime.now().isoformat()
        },
        6: {
            'id': 6,
            'surname': 'Lewis',
            'name': 'Megan',
            'age': 40,
            'position': 'mission commander',
            'speciality': 'astronaut',
            'address': 'module_1',
            'email': 'lewis@mars.org',
            'hashed_password': generate_password_hash('password6'),
            'city_from': 'Washington, D.C.',
            'modified_date': datetime.now().isoformat()
        }
    }
    next_user_id = 7


# Инициализация данных при импорте
init_users_data()


@users_api_blueprint.route('/users', methods=['GET'])
def get_users():
    """Получение всех пользователей"""
    return jsonify({
        'success': True,
        'users': list(users_store.values()),
        'total': len(users_store)
    })


@users_api_blueprint.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Получение одного пользователя по ID"""
    user = users_store.get(user_id)
    if not user:
        return jsonify({
            'success': False,
            'error': 'User not found'
        }), 404

    # Не возвращаем пароль
    user_copy = user.copy()
    user_copy.pop('hashed_password', None)

    return jsonify({
        'success': True,
        'user': user_copy
    })


@users_api_blueprint.route('/users', methods=['POST'])
def create_user():
    """Создание нового пользователя"""
    global next_user_id

    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400

    # Проверка обязательных полей
    required_fields = ['surname', 'name', 'email', 'password']
    for field in required_fields:
        if field not in data:
            return jsonify({
                'success': False,
                'error': f'Missing required field: {field}'
            }), 400

    # Проверка уникальности email
    for user in users_store.values():
        if user['email'] == data['email']:
            return jsonify({
                'success': False,
                'error': 'Email already exists'
            }), 400

    # Создание пользователя
    user_id = next_user_id
    next_user_id += 1

    user = {
        'id': user_id,
        'surname': data['surname'],
        'name': data['name'],
        'email': data['email'],
        'age': data.get('age', 25),
        'position': data.get('position', 'colonist'),
        'speciality': data.get('speciality', ''),
        'address': data.get('address', 'module_3'),
        'city_from': data.get('city_from', 'Earth'),
        'hashed_password': generate_password_hash(data['password']),
        'modified_date': datetime.now().isoformat()
    }

    users_store[user_id] = user

    # Не возвращаем пароль
    user_response = user.copy()
    user_response.pop('hashed_password', None)

    return jsonify({
        'success': True,
        'message': 'User created successfully',
        'user': user_response,
        'id': user_id
    }), 201


@users_api_blueprint.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Обновление пользователя"""
    if user_id not in users_store:
        return jsonify({
            'success': False,
            'error': 'User not found'
        }), 404

    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': 'No data provided'
        }), 400

    user = users_store[user_id]

    # Обновляем поля
    updatable_fields = ['surname', 'name', 'age', 'position', 'speciality',
                        'address', 'email', 'city_from']

    for field in updatable_fields:
        if field in data:
            user[field] = data[field]

    # Обновление пароля
    if 'password' in data:
        user['hashed_password'] = generate_password_hash(data['password'])

    user['modified_date'] = datetime.now().isoformat()

    # Не возвращаем пароль
    user_response = user.copy()
    user_response.pop('hashed_password', None)

    return jsonify({
        'success': True,
        'message': 'User updated successfully',
        'user': user_response
    })


@users_api_blueprint.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Удаление пользователя"""
    if user_id not in users_store:
        return jsonify({
            'success': False,
            'error': 'User not found'
        }), 404

    deleted_user = users_store.pop(user_id)

    # Не возвращаем пароль
    deleted_user.pop('hashed_password', None)

    return jsonify({
        'success': True,
        'message': 'User deleted successfully',
        'user': deleted_user
    })