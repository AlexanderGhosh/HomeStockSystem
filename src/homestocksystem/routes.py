from flask import redirect, render_template, url_for

from homestocksystem.application.decorators import endpoint
from homestocksystem.db.database import db_session
from homestocksystem.db.models import Basket, BasketItem, Product, ProductCategory
from homestocksystem.requests import (
    CreateBasketItemRequest,
    CreateProductCategoryRequest,
    CreateProductRequest,
)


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
        return redirect(url_for(products_page.__name__))

    @endpoint("/product/category", "POST")
    def create_product_category(request_body: CreateProductCategoryRequest):
        product_category = ProductCategory(**request_body.model_dump())
        db_session.add(product_category)
        db_session.commit()
        return redirect(url_for(categories_page.__name__))

    @endpoint("/basket", "POST")
    def create_basket(request_body: list[CreateBasketItemRequest]):
        products_by_name = {
            product.name: product for product in db_session.query(Product).all()
        }
        basket = Basket()
        db_session.add(basket)
        for item in request_body:
            product = products_by_name.get(item.product_name)
            if product is None:
                product = Product(
                    name=item.product_name,
                    description=item.product_description or "",
                )
                db_session.add(product)
                products_by_name[item.product_name] = product
            for _ in range(item.quantity):
                db_session.add(BasketItem(product=product, basket=basket))
        db_session.commit()
        return "", 201
