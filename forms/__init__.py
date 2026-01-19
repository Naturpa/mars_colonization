"""
Пакет forms содержит формы WTForms для приложения.
"""

from .login_form import LoginForm
from .register_form import RegisterForm
from .job_form import JobForm
from .department_form import DepartmentForm
from .astronaut_form import AstronautForm

__all__ = [
    'LoginForm',
    'RegisterForm',
    'JobForm',
    'DepartmentForm',
    'AstronautForm'
]

# Документация форм
FORMS_INFO = {
    'LoginForm': 'Форма авторизации пользователя',
    'RegisterForm': 'Форма регистрации нового пользователя',
    'JobForm': 'Форма создания/редактирования работы',
    'DepartmentForm': 'Форма создания/редактирования департамента',
    'AstronautForm': 'Форма записи добровольцем в миссию'
}