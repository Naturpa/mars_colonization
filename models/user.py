from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from werkzeug.security import generate_password_hash, check_password_hash
from data.db_session import Base
from datetime import datetime


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    surname = Column(String, nullable=False)
    name = Column(String, nullable=False)
    age = Column(Integer)
    position = Column(String)
    speciality = Column(String)
    address = Column(String)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    modified_date = Column(DateTime, default=datetime.now)
    city_from = Column(String, default='Не указан')

    # Связи
    jobs_as_leader = relationship('Jobs', backref='team_leader_ref', foreign_keys='Jobs.team_leader')
    departments_as_chief = relationship('Department', backref='chief_ref', foreign_keys='Department.chief')

    def set_password(self, password):
        self.hashed_password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.hashed_password, password)

    def to_dict(self):
        return {
            'id': self.id,
            'surname': self.surname,
            'name': self.name,
            'age': self.age,
            'position': self.position,
            'speciality': self.speciality,
            'address': self.address,
            'email': self.email,
            'city_from': self.city_from,
            'modified_date': self.modified_date.isoformat() if self.modified_date else None
        }

    def __repr__(self):
        return f'<Colonist> {self.id} {self.surname} {self.name}'

    # Для Flask-Login
    @property
    def is_active(self):
        return True

    @property
    def is_authenticated(self):
        return True

    @property
    def is_anonymous(self):
        return False

    def get_id(self):
        return str(self.id)