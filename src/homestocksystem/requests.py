from pydantic import BaseModel


class CreateProductRequest(BaseModel):
    name: str
    description: str | None = None


class CreateProductCategoryRequest(BaseModel):
    name: str


class CreateBasketItemRequest(BaseModel):
    product_name: str
    product_description: str | None = None
    quantity: int = 1
