from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from data.db_session import Base


class Department(Base):
    __tablename__ = 'departments'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    chief = Column(Integer, ForeignKey('users.id'), nullable=False)
    members = Column(String)
    email = Column(String)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'chief': self.chief,
            'members': self.members,
            'email': self.email
        }

    def __repr__(self):
        return f'<Department> {self.title}'