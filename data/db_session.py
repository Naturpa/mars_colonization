from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os

Base = declarative_base()
engine = None
Session = None


def global_init(db_file):
    global engine, Session, Base

    if engine:
        return

    if not db_file or not db_file.strip():
        raise Exception("Необходимо указать файл базы данных.")

    conn_str = f'sqlite:///{db_file.strip()}'

    engine = create_engine(conn_str, echo=False)
    Session = sessionmaker(bind=engine)

    from models.user import User
    from models.job import Jobs
    from models.department import Department
    from models.category import Category
    from models.job_category import job_category_association

    Base.metadata.create_all(engine)


def create_session():
    if not Session:
        raise Exception("Сессия не инициализирована. Сначала вызовите global_init().")
    return Session()