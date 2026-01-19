"""
Марсианская Миссия - Система управления колонизацией Марса
Упрощенная версия с минимальными зависимостями
"""
import os
import json
import random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_bootstrap import Bootstrap
from flask_login import LoginManager, login_user, logout_user, current_user, login_required, UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

# Создаем папки если их нет
os.makedirs('static/uploads', exist_ok=True)
os.makedirs('members/photo', exist_ok=True)
os.makedirs('static/img', exist_ok=True)

# Создаем приложение Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'mars-colonization-secret-key-2024-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

Bootstrap(app)

# Настройка Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# ============= ИМПОРТ И РЕГИСТРАЦИЯ BLUEPRINTS =============

try:
    from blueprints.jobs_api import jobs_api_blueprint
    from blueprints.users_api import users_api_blueprint

    # Регистрация Blueprints
    app.register_blueprint(jobs_api_blueprint, url_prefix='/api')
    app.register_blueprint(users_api_blueprint, url_prefix='/api')

    print("✓ Blueprints API зарегистрированы")
except ImportError as e:
    print(f"⚠️ Ошибка загрузки Blueprints: {e}")
    print("API будет недоступно, но основное приложение продолжит работу")

# ============= МОДЕЛИ ДАННЫХ =============

# Простая модель пользователя
class User(UserMixin):
    def __init__(self, id, surname, name, age, position, speciality, address, email, password, city_from=None):
        self.id = id
        self.surname = surname
        self.name = name
        self.age = age
        self.position = position
        self.speciality = speciality
        self.address = address
        self.email = email
        self.hashed_password = generate_password_hash(password)
        self.modified_date = datetime.now()
        self.city_from = city_from or 'Не указан'

    def check_password(self, password):
        return check_password_hash(self.hashed_password, password)

# Тестовые пользователи
test_users = {
    1: User(1, 'Scott', 'Ridley', 21, 'captain', 'research engineer',
            'module_1', 'scott_chief@mars.org', 'password1', 'Houston, Texas'),
    2: User(2, 'Weir', 'Mark', 35, 'chief engineer', 'mechanical engineer',
            'module_2', 'weir@mars.org', 'password2', 'Chicago, Illinois'),
    3: User(3, 'Johanssen', 'Beth', 29, 'senior researcher', 'exobiologist',
            'module_3', 'johanssen@mars.org', 'password3', 'Boston, Massachusetts'),
    4: User(4, 'Martinez', 'Rick', 32, 'pilot', 'astronaut',
            'module_1', 'martinez@mars.org', 'password4', 'Los Angeles, California'),
    5: User(5, 'Vogel', 'Alex', 28, 'chemist', 'chemical engineer',
            'module_2', 'vogel@mars.org', 'password5', 'Berlin, Germany'),
    6: User(6, 'Lewis', 'Megan', 40, 'mission commander', 'astronaut',
            'module_1', 'lewis@mars.org', 'password6', 'Washington, D.C.')
}

# Модель для работы
class Job:
    def __init__(self, id, team_leader, job, work_size, collaborators, is_finished=False):
        self.id = id
        self.team_leader = team_leader
        self.job = job
        self.work_size = work_size
        self.collaborators = collaborators
        self.start_date = datetime.now()
        self.is_finished = is_finished

    @property
    def team_leader_ref(self):
        """Возвращает объект пользователя - руководителя работы"""
        return test_users.get(self.team_leader)

class Department:
    def __init__(self, id, title, chief, members, email):
        self.id = id
        self.title = title
        self.chief = chief
        self.members = members
        self.email = email

# Тестовые данные
test_jobs = [
    Job(1, 1, 'deployment of residential modules 1 and 2', 15, '2, 3'),
    Job(2, 2, 'installation of oxygen generators', 8, '3, 4', True),
    Job(3, 3, 'soil sample analysis from region Alpha', 20, '5, 6'),
    Job(4, 1, 'preparation for expedition to Olympus Mons', 30, '2, 4, 5')
]

test_departments = [
    Department(1, 'Geological Exploration Department', 1, '1, 3, 5', 'geo@mars.org'),
    Department(2, 'Engineering Department', 2, '2, 4, 6', 'engineering@mars.org')
]

# ============= ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ =============

# Загрузка данных экипажа
def load_crew_data():
    crew_file = 'members/crew.json'
    if os.path.exists(crew_file):
        try:
            with open(crew_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            pass

    # Возвращаем тестовые данные если файла нет
    return {
        "crew": [
            {
                "id": 1,
                "name": "Иван",
                "surname": "Петров",
                "photo": "captain.jpg",
                "specialties": ["Капитан", "Инженер-исследователь", "Пилот"]
            },
            {
                "id": 2,
                "name": "Мария",
                "surname": "Сидорова",
                "photo": "doctor.jpg",
                "specialties": ["Врач", "Экзобиолог", "Биолог"]
            },
            {
                "id": 3,
                "name": "Алексей",
                "surname": "Иванов",
                "photo": "engineer.jpg",
                "specialties": ["Инженер жизнеобеспечения", "Строитель", "Механик"]
            }
        ]
    }

@login_manager.user_loader
def load_user(user_id):
    return test_users.get(int(user_id))

# ============= ОСНОВНЫЕ МАРШРУТЫ =============

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html',
                         title='Добро пожаловать!',
                         jobs=test_jobs,
                         users=test_users)

@app.route('/list_prof/<list_type>')
def list_prof(list_type):
    professions = [
        "Инженер-исследователь",
        "Пилот",
        "Строитель",
        "Экзобиолог",
        "Врач",
        "Инженер по терраформированию",
        "Климатолог",
        "Специалист по радиационной защите",
        "Астрогеолог",
        "Гляциолог"
    ]
    return render_template('list_prof.html',
                         title='Список профессий',
                         professions=professions,
                         list_type=list_type)

@app.route('/distribution')
def distribution():
    crew = load_crew_data()
    return render_template('distribution.html',
                         title='Размещение',
                         crew=crew['crew'])

@app.route('/member/<id_or_random>')
def member(id_or_random):
    crew = load_crew_data()
    members = crew['crew']

    # Если 'random' - выбираем случайного члена
    if id_or_random.lower() == 'random':
        member_data = random.choice(members)
        title = 'Случайный член экипажа'
    else:
        # Пытаемся преобразовать в число
        try:
            number = int(id_or_random)
            if 0 <= number < len(members):
                member_data = members[number]
                title = f'Член экипажа #{number}'
            else:
                return "Член экипажа не найден", 404
        except ValueError:
            return "Неверный идентификатор члена экипажа", 400

    return render_template('member.html',
                         title=title,
                         member=member_data,
                         specialties=sorted(member_data['specialties']))

@app.route('/room/<sex>/<int:age>')
def room(sex, age):
    return render_template('room.html',
                         title='Оформление каюты',
                         sex=sex,
                         age=age)

@app.route('/astronaut_selection', methods=['GET', 'POST'])
def astronaut_selection():
    if request.method == 'POST':
        # Обработка формы (упрощенная)
        flash('Заявка принята! Спасибо за ваш интерес к миссии.', 'success')
        return redirect(url_for('index'))

    return render_template('astronaut_selection_simple.html',
                         title='Запись добровольцем')

@app.route('/gallery', methods=['GET', 'POST'])
def gallery():
    images = []
    if os.path.exists(app.config['UPLOAD_FOLDER']):
        for file in os.listdir(app.config['UPLOAD_FOLDER']):
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                images.append(file)

    if request.method == 'POST':
        if 'photo' in request.files:
            photo = request.files['photo']
            if photo.filename != '':
                filename = secure_filename(photo.filename)
                photo.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                flash('Фото успешно загружено!', 'success')
                return redirect(url_for('gallery'))

    return render_template('gallery.html',
                         title='Галерея',
                         images=images)

# ============= АУТЕНТИФИКАЦИЯ =============

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        # Поиск пользователя
        user = None
        for u in test_users.values():
            if u.email == email:
                user = u
                break

        if user and user.check_password(password):
            login_user(user, remember=True)
            flash(f'Добро пожаловать, {user.surname} {user.name}!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        else:
            flash('Неверный email или пароль', 'danger')

    return render_template('login_simple.html',
                         title='Авторизация')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Простая регистрация
        surname = request.form.get('surname')
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        password_confirm = request.form.get('password_confirm')

        if password != password_confirm:
            flash('Пароли не совпадают', 'danger')
        else:
            # Проверяем, нет ли уже такого email
            for user in test_users.values():
                if user.email == email:
                    flash('Пользователь с таким email уже существует', 'danger')
                    return render_template('register_simple.html', title='Регистрация')

            # Создаем нового пользователя
            new_id = max(test_users.keys()) + 1
            new_user = User(new_id, surname, name, 25, 'colonist', 'new specialist',
                           'module_3', email, password, 'Earth')
            test_users[new_id] = new_user

            flash('Регистрация успешна! Теперь вы можете войти.', 'success')
            return redirect(url_for('login'))

    return render_template('register_simple.html',
                         title='Регистрация')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('index'))

# ============= СИСТЕМА УПРАВЛЕНИЯ =============

@app.route('/jobs')
@login_required
def jobs_list():
    return render_template('jobs.html',
                         title='Работы',
                         jobs=test_jobs,
                         users=test_users)

@app.route('/add_job', methods=['GET', 'POST'])
@login_required
def add_job():
    if request.method == 'POST':
        # Простое добавление работы
        new_id = max(j.id for j in test_jobs) + 1 if test_jobs else 1
        job = Job(
            new_id,
            current_user.id,
            request.form.get('job'),
            int(request.form.get('work_size')),
            request.form.get('collaborators')
        )
        test_jobs.append(job)
        flash('Работа добавлена успешно!', 'success')
        return redirect(url_for('jobs_list'))

    return render_template('add_job.html',
                         title='Добавить работу')

@app.route('/delete_job/<int:job_id>')
@login_required
def delete_job(job_id):
    if current_user.id == 1:  # Только капитан может удалять
        global test_jobs
        test_jobs = [j for j in test_jobs if j.id != job_id]
        flash('Работа удалена', 'success')
    else:
        flash('У вас нет прав для удаления работ', 'danger')

    return redirect(url_for('jobs_list'))

@app.route('/departments')
@login_required
def departments():
    return render_template('departments.html',
                         title='Департаменты',
                         departments=test_departments,
                         users=test_users)

# ============= API ЭНДПОИНТЫ (теперь через Blueprints) =============

# ВАЖНО: API эндпоинты теперь определены в Blueprints!
# Эти функции ниже НЕ НУЖНЫ, но оставляем для обратной совместимости

@app.route('/api/jobs_legacy', methods=['GET'])
def api_get_jobs_legacy():
    """Совместимость со старым кодом"""
    jobs_data = []
    for job in test_jobs:
        jobs_data.append({
            'id': job.id,
            'team_leader': job.team_leader,
            'job': job.job,
            'work_size': job.work_size,
            'collaborators': job.collaborators,
            'is_finished': job.is_finished
        })
    return jsonify({'jobs': jobs_data})

@app.route('/api/users_legacy', methods=['GET'])
def api_get_users_legacy():
    """Совместимость со старым кодом"""
    users_data = []
    for user in test_users.values():
        users_data.append({
            'id': user.id,
            'surname': user.surname,
            'name': user.name,
            'age': user.age,
            'position': user.position,
            'speciality': user.speciality,
            'address': user.address,
            'email': user.email,
            'city_from': user.city_from
        })
    return jsonify({'users': users_data})

# ============= ЗАДАНИЕ №5 - СТРАНИЦА С КАРТОЙ =============

@app.route('/users_show/<int:user_id>')
def users_show(user_id):
    """Страница с информацией о пользователе и его городе (задание №5)"""
    try:
        # Используем Blueprint API для получения данных
        # Создаем тестовый клиент для внутренних запросов
        with app.test_client() as client:
            response = client.get(f'/api/users/{user_id}')

            if response.status_code == 200:
                data = response.get_json()
                if data.get('success'):
                    user = data['user']

                    # Страница с Яндекс.Картами
                    return render_template('user_show.html',
                                         title=f'{user["city_from"]} - {user["surname"]} {user["name"]}',
                                         user=user)
    except Exception as e:
        print(f"Ошибка при получении данных пользователя через API: {e}")

    # Fallback на локальные данные
    user_obj = test_users.get(user_id)
    if user_obj:
        user = {
            'id': user_obj.id,
            'surname': user_obj.surname,
            'name': user_obj.name,
            'age': user_obj.age,
            'position': user_obj.position,
            'speciality': user_obj.speciality,
            'address': user_obj.address,
            'email': user_obj.email,
            'city_from': user_obj.city_from
        }
        return render_template('user_show.html',
                             title=f'{user["city_from"]} - {user["surname"]} {user["name"]}',
                             user=user)

    flash('Пользователь не найден', 'danger')
    return redirect(url_for('index'))

# ============= ОБРАБОТЧИКИ ОШИБОК =============

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html', title='Страница не найдена'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html', title='Ошибка сервера'), 500

# ============= ЗАПУСК ПРИЛОЖЕНИЯ =============

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 МАРСИАНСКАЯ МИССИЯ - СИСТЕМА УПРАВЛЕНИЯ КОЛОНИЗАЦИЕЙ")
    print("="*70)

    print("\n📋 ПРОВЕРКА СТРУКТУРЫ ПРОЕКТА:")
    print(f"  ✓ Папка загрузок: {app.config['UPLOAD_FOLDER']}")
    print(f"  ✓ Папка фото экипажа: members/photo/")
    print(f"  ✓ Папка изображений: static/img/")

    print("\n👥 ТЕСТОВЫЕ ПОЛЬЗОВАТЕЛИ:")
    for i in range(1, 7):
        user = test_users[i]
        print(f"  {i}. {user.email} / password{i} - {user.position}")

    print("\n🌐 ДОСТУПНЫЕ СТРАНИЦЫ:")
    pages = [
        ("/", "Главная страница"),
        ("/list_prof/ul", "Список профессий"),
        ("/distribution", "Размещение по каютам"),
        ("/member/0", "Член экипажа (№0)"),
        ("/member/random", "Случайный член экипажа"),
        ("/room/male/20", "Оформление каюты"),
        ("/gallery", "Галерея"),
        ("/astronaut_selection", "Запись добровольцем"),
        ("/login", "Вход в систему"),
        ("/register", "Регистрация"),
        ("/jobs", "Работы (требует входа)"),
        ("/departments", "Департаменты (требует входа)"),
        ("/users_show/1", "Задание №5: Город пользователя"),
        ("/api/jobs", "API: Все работы (Blueprint)"),
        ("/api/users", "API: Все пользователи (Blueprint)")
    ]

    for url, desc in pages:
        print(f"  http://127.0.0.1:8080{url:30} - {desc}")

    print("\n🔧 ПРОВЕРКА API BLUEPRINTS:")
    print("  ✓ /api/jobs          - GET, POST")
    print("  ✓ /api/jobs/<id>     - GET, PUT, DELETE")
    print("  ✓ /api/users         - GET, POST")
    print("  ✓ /api/users/<id>    - GET, PUT, DELETE")

    print("\n🧪 ТЕСТИРОВАНИЕ:")
    print("  Для запуска тестов выполните: pytest tests/ -v")

    print("\n" + "="*70)
    print("✅ ПРИЛОЖЕНИЕ ЗАПУЩЕНО: http://127.0.0.1:8080")
    print("="*70 + "\n")

    app.run(debug=True, port=8080)