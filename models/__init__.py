"""
Пакет models содержит модели SQLAlchemy для базы данных.
"""

from .user import User
from .job import Jobs
from .department import Department
from .category import Category
from .job_category import job_category_association

__all__ = [
    'User',
    'Jobs',
    'Department',
    'Category',
    'job_category_association'
]

# Документация моделей
MODELS_DOC = {
    'User': 'Модель пользователя (колониста)',
    'Jobs': 'Модель работы/задания',
    'Department': 'Модель департамента',
    'Category': 'Модель категории работ',
    'job_category_association': 'Ассоциативная таблица для связи многие-ко-многим между работами и категориями'
}


def get_model_documentation():
    """Возвращает документацию по всем моделям."""
    return MODELS_DOC


def initialize_models():
    """Инициализирует все модели в системе."""
    print(f"Загружено моделей: {len(__all__)}")
    for model_name in __all__:
        if model_name != 'job_category_association':
            print(f"  - {model_name}: {MODELS_DOC.get(model_name, 'Без описания')}")

    return __all__


# Автоматическая инициализация при импорте
if __name__ != '__main__':
    initialize_models()