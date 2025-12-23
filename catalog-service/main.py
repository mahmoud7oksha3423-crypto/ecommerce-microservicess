from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Catalog Service")

class Product(BaseModel):
    id: int
    name: str
    price: float

products_db = []

@app.get("/products", response_model=List[Product])
def get_products():
    return products_db

@app.post("/products", response_model=Product)
def create_product(product: Product):
    products_db.append(product)
    return product
