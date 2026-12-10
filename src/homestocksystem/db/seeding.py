# ruff: noqa: S311
import random
from datetime import datetime, timedelta

from homestocksystem.db.database import db_session
from homestocksystem.db.models import Product, ProductCategory

_PRODUCT_CATEGORY = [
    "Meat",
    "Vegetable",
    "Oil",
    "Dairy",
    "Fruit",
    "Bakery",
    "Grains",
    "Pasta",
    "Canned Goods",
    "Beverages",
    "Coffee",
    "Tea",
    "Condiments",
    "Snacks",
    "Frozen Foods",
    "Breakfast Foods",
    "Cleaning Supplies",
    "Personal Care",
    "Health & Wellness",
    "Other",
]


_PRODUCTS = [
    ("Whole Milk (2.272L)", "Fresh whole milk, 2.272 litres."),
    ("Free Range Eggs (6 pack)", "Six free range eggs."),
    ("White Bread (800g)", "Soft white sliced bread, 800 grams."),
    ("Pasta (500g)", "Dried pasta for everyday meals, 500 grams."),
    ("Basmati Rice (1kg)", "Long grain basmati rice, 1 kilogram."),
    ("Spaghetti (500g)", "Dried durum wheat spaghetti, 500 grams."),
    ("Chopped Tomatoes (400g)", "Tin of chopped tomatoes, 400 grams."),
    ("Baked Beans (410g)", "Baked beans in tomato sauce, 410 grams."),
    ("Cheddar Cheese (400g)", "Mature cheddar cheese, 400 grams."),
    ("Salted Butter (250g)", "Salted dairy butter, 250 grams."),
    ("Greek Style Yogurt (500g)", "Thick Greek style natural yogurt, 500 grams."),
    ("Bananas (5 pack)", "Five loose bananas."),
    ("Apples (6 pack)", "Pack of six fresh apples."),
    ("Chicken Breast Fillets (600g)", "Fresh chicken breast fillets, 600 grams."),
    ("Minced Beef 5% Fat (500g)", "Lean beef mince with 5% fat, 500 grams."),
    ("Orange Juice (1L)", "Smooth orange juice, 1 litre."),
    ("Tea Bags (80 pack)", "Pack of 80 everyday tea bags."),
    ("Ground Coffee (200g)", "Roasted ground coffee, 200 grams."),
    ("Olive Oil (500ml)", "Extra virgin olive oil, 500 millilitres."),
    ("Vegetable Stock Cubes (10 pack)", "Pack of 10 vegetable stock cubes."),
]


def seed_db():
    """Seeds the database."""
    _seed_product_types()
    _seed_products()
    db_session.commit()


def _seed_products():
    """Seeds the database with products."""
    now = datetime.now()
    existing_names = {name for (name,) in db_session.query(Product.name).all()}
    categories = ProductCategory.query.all()

    products = []
    for name, description in _PRODUCTS:
        if name in existing_names:
            continue

        existing_names.add(name)
        products.append(
            Product(
                name=name,
                description=description,
                date_created=now + timedelta(days=-random.randint(0, 700)),
                categories=set(
                    random.choices(categories, k=random.randint(1, 5))
                ),
            )
        )
    db_session.add_all(products)


def _seed_product_types():
    """Seeds the database with product types."""
    existing_names = {
        name for (name,) in db_session.query(ProductCategory.name).all()
    }
    categories = []
    for type_name in _PRODUCT_CATEGORY:
        if type_name in existing_names:
            continue

        existing_names.add(type_name)
        categories.append(ProductCategory(name=type_name))

    db_session.add_all(categories)
    db_session.flush()
