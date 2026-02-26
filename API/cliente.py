import requests

BASE_URL = "http://127.0.0.1:8000"

def mostrar_productos():
    response = requests.get(f"{BASE_URL}/products")
    print("\n📦 Productos actuales:")
    print(response.json())

def agregar_producto():
    print("\nAgregar nuevo producto")
    
    id_producto = int(input("ID: "))
    nombre = input("Nombre: ")
    stock = int(input("Stock: "))

    nuevo_producto = {
        "id": id_producto,
        "name": nombre,
        "stock": stock
    }

    response = requests.post(f"{BASE_URL}/products", json=nuevo_producto)
    
    print("\nRespuesta del servidor:")
    print(response.json())


while True:
    print("\n===== INVENTORY CLIENT =====")
    print("1. Ver productos")
    print("2. Agregar producto")
    print("3. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        mostrar_productos()
    elif opcion == "2":
        agregar_producto()
    elif opcion == "3":
        break
    else:
        print("Opción inválida")
