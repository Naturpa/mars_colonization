"""
Пакет blueprints содержит модули с API Blueprints для приложения.
"""

from .jobs_api import jobs_api_blueprint
from .users_api import users_api_blueprint

__all__ = ['jobs_api_blueprint', 'users_api_blueprint']

print("Blueprints загружены успешно")