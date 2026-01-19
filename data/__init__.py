"""
Пакет data содержит модули для работы с базой данных.
"""

from .db_session import Base, engine, Session, global_init, create_session

__all__ = [
    'Base',
    'engine',
    'Session',
    'global_init',
    'create_session'
]

def initialize_database(db_file="mars_explorer.db"):
    """Инициализирует базу данных."""
    global_init(db_file)
    print(f"База данных инициализирована: {db_file}")