"""
Пакет tests содержит модульные тесты для приложения.
"""

import os
import sys

# Добавляем корневую директорию проекта в путь Python
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Конфигурация тестирования
TEST_CONFIG = {
    'database_url': 'sqlite:///:memory:',
    'testing': True,
    'debug': False,
    'secret_key': 'test-secret-key',
    'csrf_enabled': False
}

# Импорт всех тестовых модулей
__all__ = ['test_jobs_api', 'test_users_api']


def setup_test_environment():
    """Настройка тестового окружения."""
    print("=" * 60)
    print("НАСТРОЙКА ТЕСТОВОГО ОКРУЖЕНИЯ")
    print("=" * 60)

    # Устанавливаем переменные окружения для тестов
    os.environ['FLASK_ENV'] = 'testing'
    os.environ['TESTING'] = 'true'

    print(f"База данных: {TEST_CONFIG['database_url']}")
    print(f"Тестовые модули: {len(__all__)}")

    return TEST_CONFIG


def run_all_tests():
    """Запуск всех тестов."""
    import pytest

    print("\n" + "=" * 60)
    print("ЗАПУСК ВСЕХ ТЕСТОВ")
    print("=" * 60)

    # Получаем путь к директории tests
    test_dir = os.path.dirname(os.path.abspath(__file__))

    # Запускаем pytest
    return pytest.main([test_dir, '-v'])


# Автоматическая настройка при импорте в тестовом режиме
if 'pytest' in sys.modules or 'unittest' in sys.modules:
    setup_test_environment()

# Документация по тестам
TEST_DOCUMENTATION = """
Тесты приложения Mars Colonization Mission

Структура тестов:
├── test_jobs_api.py     - Тесты API для работ
├── test_users_api.py    - Тесты API для пользователей
└── __init__.py         - Конфигурация тестов

Запуск тестов:
1. Через pytest: python -m pytest tests/
2. Через unittest: python -m unittest discover tests
3. Через встроенную функцию: from tests import run_all_tests

Требования к тестам:
- Все тесты должны быть независимыми
- Каждый тест должен очищать за собой данные
- Тесты должны покрывать позитивные и негативные сценарии
- Использовать фикстуры для настройки тестового окружения
"""

if __name__ == '__main__':
    print(TEST_DOCUMENTATION)
    setup_test_environment()

    # Запускаем тесты если файл запущен напрямую
    if len(sys.argv) > 1 and sys.argv[1] == 'run':
        sys.exit(run_all_tests())