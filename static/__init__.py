"""
Пакет static содержит статические файлы приложения.
"""

import os

STATIC_PATHS = {
    'css': 'css/style.css',
    'js': 'js/',
    'img': 'img/',
    'uploads': 'uploads/'
}


def get_static_path(static_type):
    """Возвращает путь к статическому файлу по типу."""
    return STATIC_PATHS.get(static_type, '')


def list_static_files():
    """Список всех статических файлов."""
    static_dir = os.path.dirname(os.path.abspath(__file__))
    files = {}

    for root, dirs, filenames in os.walk(static_dir):
        relative_path = os.path.relpath(root, static_dir)
        if relative_path == '.':
            continue
        files[relative_path] = filenames

    return files