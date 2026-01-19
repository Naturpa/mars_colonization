from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from data.db_session import Base
from datetime import datetime


class Jobs(Base):
    __tablename__ = 'jobs'

    id = Column(Integer, primary_key=True, autoincrement=True)
    team_leader = Column(Integer, ForeignKey('users.id'), nullable=False)
    job = Column(String, nullable=False)
    work_size = Column(Integer, nullable=False)
    collaborators = Column(String)
    start_date = Column(DateTime, default=datetime.now)
    end_date = Column(DateTime)
    is_finished = Column(Boolean, default=False)

    # Связь с категориями
    categories = relationship('Category', secondary='job_category', back_populates='jobs')

    def to_dict(self):
        return {
            'id': self.id,
            'team_leader': self.team_leader,
            'job': self.job,
            'work_size': self.work_size,
            'collaborators': self.collaborators,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'is_finished': self.is_finished,
            'categories': [category.name for category in self.categories]
        }

    def __repr__(self):
        return f'<Job> {self.job}'