#!/usr/bin/env python3
"""
Скрипт для инициализации базы данных и создания тестовых данных
"""
import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # Пытаемся импортировать модули
    from data.db_session import global_init, create_session
    from models.user import User
    from models.job import Jobs
    from models.department import Department
    from models.category import Category
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    print("Проверьте структуру проекта:")
    print("1. Папка 'data' с файлами __init__.py и db_session.py")
    print("2. Папка 'models' с файлами __init__.py и моделями")
    sys.exit(1)

from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta


def create_test_data():
    """Создание тестовых данных"""
    db_sess = create_session()

    try:
        # Очистка существующих данных (если есть)
        db_sess.query(Jobs).delete()
        db_sess.query(User).delete()
        db_sess.query(Department).delete()
        db_sess.query(Category).delete()
        db_sess.commit()
    except:
        db_sess.rollback()
        print("Таблицы еще не существуют, продолжаем создание...")

    # Создание категорий
    categories = [
        'Исследования',
        'Строительство',
        'Техническое обслуживание',
        'Научные работы',
        'Экспедиции',
        'Безопасность',
        'Медицина',
        'Связь'
    ]

    category_objects = []
    for cat_name in categories:
        category = Category(name=cat_name)
        db_sess.add(category)
        category_objects.append(category)

    db_sess.commit()

    # Создание пользователей
    users_data = [
        {
            'surname': 'Scott',
            'name': 'Ridley',
            'age': 21,
            'position': 'captain',
            'speciality': 'research engineer',
            'address': 'module_1',
            'email': 'scott_chief@mars.org',
            'city_from': 'Houston, Texas'
        },
        {
            'surname': 'Weir',
            'name': 'Mark',
            'age': 35,
            'position': 'chief engineer',
            'speciality': 'mechanical engineer',
            'address': 'module_2',
            'email': 'weir@mars.org',
            'city_from': 'Chicago, Illinois'
        },
        {
            'surname': 'Johanssen',
            'name': 'Beth',
            'age': 29,
            'position': 'senior researcher',
            'speciality': 'exobiologist',
            'address': 'module_3',
            'email': 'johanssen@mars.org',
            'city_from': 'Boston, Massachusetts'
        },
        {
            'surname': 'Martinez',
            'name': 'Rick',
            'age': 32,
            'position': 'pilot',
            'speciality': 'astronaut',
            'address': 'module_1',
            'email': 'martinez@mars.org',
            'city_from': 'Los Angeles, California'
        },
        {
            'surname': 'Vogel',
            'name': 'Alex',
            'age': 28,
            'position': 'chemist',
            'speciality': 'chemical engineer',
            'address': 'module_2',
            'email': 'vogel@mars.org',
            'city_from': 'Berlin, Germany'
        },
        {
            'surname': 'Lewis',
            'name': 'Megan',
            'age': 40,
            'position': 'mission commander',
            'speciality': 'astronaut',
            'address': 'module_1',
            'email': 'lewis@mars.org',
            'city_from': 'Washington, D.C.'
        }
    ]

    user_objects = []
    for i, user_data in enumerate(users_data):
        user = User(
            surname=user_data['surname'],
            name=user_data['name'],
            age=user_data['age'],
            position=user_data['position'],
            speciality=user_data['speciality'],
            address=user_data['address'],
            email=user_data['email'],
            hashed_password=generate_password_hash(f'password{i + 1}'),
            modified_date=datetime.now(),
            city_from=user_data['city_from']
        )
        db_sess.add(user)
        user_objects.append(user)

    db_sess.commit()

    # Создание работ
    jobs_data = [
        {
            'team_leader': 1,
            'job': 'deployment of residential modules 1 and 2',
            'work_size': 15,
            'collaborators': '2, 3',
            'start_date': datetime.now() - timedelta(days=5),
            'is_finished': False
        },
        {
            'team_leader': 2,
            'job': 'installation of oxygen generators',
            'work_size': 8,
            'collaborators': '3, 4',
            'start_date': datetime.now() - timedelta(days=3),
            'is_finished': True
        },
        {
            'team_leader': 3,
            'job': 'soil sample analysis from region Alpha',
            'work_size': 20,
            'collaborators': '5, 6',
            'start_date': datetime.now() - timedelta(days=1),
            'is_finished': False
        },
        {
            'team_leader': 1,
            'job': 'preparation for expedition to Olympus Mons',
            'work_size': 30,
            'collaborators': '2, 4, 5',
            'start_date': datetime.now(),
            'is_finished': False
        }
    ]

    for job_data in jobs_data:
        job = Jobs(
            team_leader=job_data['team_leader'],
            job=job_data['job'],
            work_size=job_data['work_size'],
            collaborators=job_data['collaborators'],
            start_date=job_data['start_date'],
            is_finished=job_data['is_finished']
        )
        db_sess.add(job)

    # Добавляем категории к работам (после создания работ)
    all_jobs = db_sess.query(Jobs).all()
    if all_jobs and category_objects:
        # Первой работе добавляем первые 2 категории
        if len(all_jobs) > 0:
            all_jobs[0].categories = category_objects[:2]
        # Второй работе добавляем следующие 2 категории
        if len(all_jobs) > 1:
            all_jobs[1].categories = category_objects[2:4]
        # Третьей работе добавляем следующие 2 категории
        if len(all_jobs) > 2:
            all_jobs[2].categories = category_objects[4:6]
        # Четвертой работе добавляем последние 2 категории
        if len(all_jobs) > 3:
            all_jobs[3].categories = category_objects[6:]

    # Создание департаментов
    dept = Department(
        title='Geological Exploration Department',
        chief=1,
        members='1, 3, 5',
        email='geo@mars.org'
    )
    db_sess.add(dept)

    dept2 = Department(
        title='Engineering Department',
        chief=2,
        members='2, 4, 6',
        email='engineering@mars.org'
    )
    db_sess.add(dept2)

    db_sess.commit()

    print("Тестовые данные успешно созданы!")
    print(f"Создано пользователей: {len(user_objects)}")
    print(f"Создано работ: {len(jobs_data)}")
    print(f"Создано департаментов: 2")
    print(f"Создано категорий: {len(category_objects)}")

    return True


def main():
    """Основная функция"""
    print("=" * 60)
    print("Инициализация базы данных марсианской миссии")
    print("=" * 60)

    # Инициализация БД
    try:
        global_init("mars_explorer.db")
        print("✓ База данных инициализирована")
    except Exception as e:
        print(f"✗ Ошибка инициализации БД: {e}")
        return False

    # Создание тестовых данных
    try:
        if create_test_data():
            print("\n" + "=" * 60)
            print("ТЕСТОВЫЕ ДАННЫЕ СОЗДАНЫ")
            print("=" * 60)

            print("\nДоступные пользователи:")
            print("1. scott_chief@mars.org / password1 (Капитан)")
            print("2. weir@mars.org / password2 (Главный инженер)")
            print("3. johanssen@mars.org / password3 (Исследователь)")
            print("4. martinez@mars.org / password4 (Пилот)")
            print("5. vogel@mars.org / password5 (Химик)")
            print("6. lewis@mars.org / password6 (Командир миссии)")

            print("\nAPI Endpoints:")
            print("- GET  /api/jobs     - Список работ")
            print("- GET  /api/users    - Список пользователей")
            print("- POST /api/jobs     - Создать работу")
            print("- POST /api/users    - Создать пользователя")

            print("\nБаза данных успешно инициализирована!")
            return True
    except Exception as e:
        print(f"✗ Ошибка создания тестовых данных: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    success = main()
    if success:
        print("\nЗапустите приложение:")
        print("  python app.py")
        print("\nОткройте в браузере: http://127.0.0.1:8080")
    else:
        print("\nИнициализация не удалась. Проверьте структуру проекта.")
        sys.exit(1)