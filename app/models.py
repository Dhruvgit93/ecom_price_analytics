from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String)
    title = Column(String)
    price = Column(Float)
    rating = Column(Float)
    reviews = Column(Integer)
    product_url = Column(String)
    image_url = Column(String)
    search_keyword = Column(String)
    scraped_at = Column(DateTime, default=datetime.utcnow)
