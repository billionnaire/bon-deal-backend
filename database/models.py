from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

Base = declarative_base()

class ProductPrice(Base):
    __tablename__ = "product_prices"
    id = Column(Integer, primary_key=True)
    site = Column(String)
    title = Column(String)
    price = Column(Float)
    link = Column(String)
    searched_at = Column(DateTime, default=datetime.utcnow)
