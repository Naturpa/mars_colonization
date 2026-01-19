from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from data.db_session import Base


class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False, unique=True)

    jobs = relationship('Jobs', secondary='job_category', back_populates='categories')

    def __repr__(self):
        return f'<Category> {self.name}'