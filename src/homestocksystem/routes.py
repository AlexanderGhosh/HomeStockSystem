from flask import redirect, render_template

from homestocksystem.application.decorators import endpoint
from homestocksystem.db.models import User
from homestocksystem.requests import CreateProductRequest


def load_routes():
    @endpoint('/')
    def index():
        all_users = User.query.all()
        a = all_users[0]
        return render_template("index.html", name=a.name)


    @endpoint("/product", "POST", form_type=CreateProductRequest)
    def create_product(request_body: CreateProductRequest):
        print(request_body.model_dump())
        return redirect("/")
