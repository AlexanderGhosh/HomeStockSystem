from pydantic import BaseModel


class CreateProductRequest(BaseModel):
    name: str
    description: str | None = None


class CreateItemRequest(BaseModel):
    product_name: str  # this is the product name
