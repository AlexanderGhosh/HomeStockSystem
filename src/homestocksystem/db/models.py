from datetime import datetime

from sqlalchemy import Column, Date, ForeignKey, Integer, String

from homestocksystem.db.database import DbModel


class User(DbModel):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    email = Column(String(120), nullable=False)


class Product(DbModel):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)
    description = Column(String(120), nullable=False)
    date_created = Column(Date, nullable=False, default=datetime.now())


class Item(DbModel):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    date_created = Column(Date, nullable=False, default=datetime.now())
