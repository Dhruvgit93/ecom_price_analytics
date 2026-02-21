from sqlalchemy import Column, Integer, String, Float, JSON
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(String, index=True)
    title = Column(String)
    price = Column(String)
    rating = Column(String)
    platform = Column(String)
    data = Column(JSON)

class Job(Base):
    __tablename__ = "jobs"
    id = Column(String, primary_key=True, index=True)
    keyword = Column(String)
    platform = Column(String)
    limit = Column(Integer)
    status = Column(String)
    progress = Column(Float)
