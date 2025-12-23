from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI(title="Order Service")

# in-memory database
orders_db = {}

class Order(BaseModel):
    id: str
    items: List[str]
    status: str

class CreateOrder(BaseModel):
    items: List[str]

@app.post("/orders")
def create_order(order: CreateOrder):
    order_id = str(uuid.uuid4())
    new_order = {
        "id": order_id,
        "items": order.items,
        "status": "pending"
    }
    orders_db[order_id] = new_order
    return new_order

@app.get("/orders")
def get_orders():
    return list(orders_db.values())

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    return orders_db.get(order_id, {"error": "Order not found"})

@app.put("/orders/{order_id}/pay")
def pay_order(order_id: str):
    if order_id in orders_db:
        orders_db[order_id]["status"] = "paid"
        return orders_db[order_id]
    return {"error": "Order not found"}

