from sqlalchemy import Table, Column, Integer, ForeignKey
from data.db_session import Base

job_category_association = Table('job_category', Base.metadata,
    Column('job_id', Integer, ForeignKey('jobs.id'), primary_key=True),
    Column('category_id', Integer, ForeignKey('categories.id'), primary_key=True)
)