from datetime import datetime
from typing import Any

from sqlalchemy import JSON, Column, Date, ForeignKey, Integer, String, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from homestocksystem.db.database import DbModel

_product_product_category = Table(
    "product_product_category",
    DbModel.metadata,
    Column("product_id", Integer, ForeignKey("products.id")),
    Column("product_category_id", Integer, ForeignKey("product_categories.id")),
)


class ProductCategory(DbModel):
    __tablename__ = "product_categories"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)
    products: Mapped[set[Product]] = relationship(
        secondary=_product_product_category, back_populates="categories"
    )


class Product(DbModel):
    """A product which was purchased this dones not link to price."""

    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)
    description = Column(String(120), nullable=False)
    meta_data = Column(JSON, nullable=False, default={})
    date_created = Column(Date, nullable=False, default=datetime.now())
    categories: Mapped[set[ProductCategory]] = relationship(
        secondary=_product_product_category,
        back_populates="products",
    )

    @validates("meta_data")
    def validate_meta(self, _key: str, value: Any) -> dict[str, Any]:
        if not isinstance(value, dict):
            raise TypeError("meta_data must be a dict")
        return value


class Basket(DbModel):
    """A collection of items."""

    __tablename__ = "baskets"
    id = Column(Integer, primary_key=True)
    date_created = Column(Date, nullable=False, default=datetime.now())
    items: Mapped[set[BasketItem]] = relationship(back_populates="basket")


class BasketItem(DbModel):
    """A basket item which was purchased this dones not link to price."""

    __tablename__ = "basket_items"
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    product: Mapped[Product] = relationship()
    basket_id: Mapped[int] = mapped_column(ForeignKey(Basket.__tablename__ + ".id"))
    basket: Mapped[Basket] = relationship(back_populates="items")
