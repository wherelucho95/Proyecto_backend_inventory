from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Simulamos una base de datos en memoria (lista)
products_db = [
    {"id": 1, "name": "Laptop", "stock": 10},
    {"id": 2, "name": "Mouse", "stock": 50},
]

# Modelo para validar lo que el cliente manda
class Product(BaseModel):
    id: int
    name: str
    stock: int


@app.get("/")
def home():
    return {"message": "Bienvenido a Inventory API"}


@app.get("/products")
def get_products():
    return products_db


@app.post("/products")
def add_product(product: Product):
    products_db.append(product.dict())
    return {"message": "Producto agregado correctamente", "product": product}
