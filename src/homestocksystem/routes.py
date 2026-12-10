from flask import redirect, render_template, url_for

from homestocksystem.application.decorators import endpoint
from homestocksystem.db.database import db_session
from homestocksystem.db.models import Product, ProductCategory
from homestocksystem.requests import CreateProductRequest


def load_routes():
    @endpoint("/")
    def index_page():
        return render_template("index.jinja")

    @endpoint("/products")
    def products_page():
        products = Product.query.all()
        return render_template("products.jinja", products=products)

    @endpoint("/categories")
    def categories_page():
        categories = db_session.query(ProductCategory).all()
        return render_template("categories.jinja", categories=categories)

    @endpoint("/product", "POST")
    def create_product(request_body: CreateProductRequest):
        product = Product(**request_body.model_dump())
        db_session.add(product)
        db_session.commit()
        return redirect(url_for("products_page"))
