from fastapi import FastAPI

app = FastAPI()


# LISTAS DEL PROYECTO

productos = [
    {"id": 1, "nombre": "Monitor", "stock": 10},
    {"id": 2, "nombre": "Teclado", "stock": 15}
]

proveedores = [
    {"id": 1, "nombre": "TechSupplier"},
    {"id": 2, "nombre": "CompuGlobal"}
]

clientes = [
    {"id": 1, "nombre": "Andres"},
    {"id": 2, "nombre": "Carlos"}
]

ventas = []

# RUTA PRINCIPAL

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido al sistema CAETECH"}


# PRODUCTOS

# GET - Ver productos
@app.get("/productos")
def obtener_productos():
    return {"productos": productos}

# POST - Agregar producto
@app.post("/productos")
def agregar_producto(id: int, nombre: str, stock: int):

    nuevo_producto = {
        "id": id,
        "nombre": nombre,
        "stock": stock
    }

    productos.append(nuevo_producto)

    return {
        "mensaje": "Producto agregado correctamente",
        "producto": nuevo_producto
    }

# PUT - Actualizar producto
@app.put("/productos/{id}")
def actualizar_producto(id: int, nombre: str, stock: int):

    for producto in productos:
        if producto["id"] == id:
            producto["nombre"] = nombre
            producto["stock"] = stock

            return {
                "mensaje": "Producto actualizado",
                "producto": producto
            }

    return {"mensaje": "Producto no encontrado"}

# DELETE - Eliminar producto
@app.delete("/productos/{id}")
def eliminar_producto(id: int):

    for producto in productos:
        if producto["id"] == id:
            productos.remove(producto)

            return {
                "mensaje": "Producto eliminado"
            }

    return {"mensaje": "Producto no encontrado"}


# PROVEEDORES

@app.get("/proveedores")
def obtener_proveedores():
    return {"proveedores": proveedores}

@app.post("/proveedores")
def agregar_proveedor(id: int, nombre: str):

    nuevo_proveedor = {
        "id": id,
        "nombre": nombre
    }

    proveedores.append(nuevo_proveedor)

    return {
        "mensaje": "Proveedor agregado",
        "proveedor": nuevo_proveedor
    }

# CLIENTES

@app.get("/clientes")
def obtener_clientes():
    return {"clientes": clientes}

@app.post("/clientes")
def agregar_cliente(id: int, nombre: str):

    nuevo_cliente = {
        "id": id,
        "nombre": nombre
    }

    clientes.append(nuevo_cliente)

    return {
        "mensaje": "Cliente agregado",
        "cliente": nuevo_cliente
    }

# VENTAS

@app.get("/ventas")
def obtener_ventas():
    return {"ventas": ventas}

@app.post("/ventas")
def registrar_venta(id: int, cliente: str, producto: str):

    nueva_venta = {
        "id": id,
        "cliente": cliente,
        "producto": producto
    }

    ventas.append(nueva_venta)

    return {
        "mensaje": "Venta registrada",
        "venta": nueva_venta
    }