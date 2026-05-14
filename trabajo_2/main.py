from fastapi import FastAPI, HTTPException, Query, Path
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Casetech API",
    description="Sistema de gestión para empresa de casetones"
)

class Usuario(BaseModel):
    id_usuario: int
    primer_nombre: str
    apellido: str
    correo: str
    telefono: str
    rol: str

class Material(BaseModel):
    id_material: int
    nombre: str
    cantidad: float
    tipo_material: str
    id_proveedor: int

class Producto(BaseModel):
    id_producto: int
    nombre: str
    descripcion: str
    precio: float
    id_material: int

class Cotizacion(BaseModel):
    id_cotizacion: int
    id_usuario: int
    producto: str
    cantidad: int
    precio_total: float
    estado: str

class Inventario(BaseModel):
    id_inventario: int
    id_producto: int
    cantidad: int
    fecha_actualizacion: str


# Usuarios

usuarios = [
    {
        "id_usuario": 1,
        "primer_nombre": "Carlos",
        "apellido": "Ramírez",
        "correo": "carlos@casetech.com",
        "telefono": "3001234567",
        "rol": "admin"
    },
    {
        "id_usuario": 2,
        "primer_nombre": "Laura",
        "apellido": "Gómez",
        "correo": "laura@gmail.com",
        "telefono": "3109876543",
        "rol": "cliente"
    },
    {
        "id_usuario": 3,
        "primer_nombre": "Pedro",
        "apellido": "Díaz",
        "correo": "pedro@gmail.com",
        "telefono": "3154443322",
        "rol": "bodeguero"
    }
]

# Materiales

materiales = [
    {
        "id_material": 1,
        "nombre": "Cemento",
        "cantidad": 150.0,
        "tipo_material": "Construcción",
        "id_proveedor": 1
    },
    {
        "id_material": 2,
        "nombre": "Arena",
        "cantidad": 200.0,
        "tipo_material": "Construcción",
        "id_proveedor": 1
    },
    {
        "id_material": 3,
        "nombre": "Acero",
        "cantidad": 10.0,
        "tipo_material": "Metálico",
        "id_proveedor": 2
    }
]

# Productos

productos = [
    {
        "id_producto": 1,
        "nombre": "Casetón 60x60",
        "descripcion": "Casetón estándar para losa aligerada",
        "precio": 12500.0,
        "id_material": 1
    },
    {
        "id_producto": 2,
        "nombre": "Casetón 50x50",
        "descripcion": "Casetón pequeño para entrepisos",
        "precio": 9800.0,
        "id_material": 1
    },
    {
        "id_producto": 3,
        "nombre": "Casetón 70x70",
        "descripcion": "Casetón grande para obras mayores",
        "precio": 15000.0,
        "id_material": 1
    }
]

# Cotizaciones

cotizaciones = [
    {
        "id_cotizacion": 1,
        "id_usuario": 2,
        "producto": "Casetón 60x60",
        "cantidad": 100,
        "precio_total": 1250000.0,
        "estado": "pendiente"
    },
    {
        "id_cotizacion": 2,
        "id_usuario": 2,
        "producto": "Casetón 50x50",
        "cantidad": 50,
        "precio_total": 490000.0,
        "estado": "aprobada"
    },
    {
        "id_cotizacion": 3,
        "id_usuario": 3,
        "producto": "Casetón 70x70",
        "cantidad": 30,
        "precio_total": 450000.0,
        "estado": "rechazada"
    }
]

# Inventario

inventario = [
    {
        "id_inventario": 1,
        "id_producto": 1,
        "cantidad": 500,
        "fecha_actualizacion": "2025-05-01"
    },
    {
        "id_inventario": 2,
        "id_producto": 2,
        "cantidad": 300,
        "fecha_actualizacion": "2025-05-03"
    },
    {
        "id_inventario": 3,
        "id_producto": 3,
        "cantidad": 80,
        "fecha_actualizacion": "2025-05-10"
    }
]

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de Casetech"}


# Usuarios

@app.get("/usuarios")
def obtener_usuarios(
    nombre: Optional[str] = Query(None),
    correo: Optional[str] = Query(None)
):
    resultado = usuarios

    if nombre:
        resultado = [
            u for u in resultado
            if nombre.lower() in u["primer_nombre"].lower()
        ]

    if correo:
        resultado = [
            u for u in resultado
            if correo.lower() in u["correo"].lower()
        ]

    return resultado


@app.get("/usuarios/{id_usuario}")
def obtener_usuario(
    id_usuario: int = Path(..., ge=1)
):
    for u in usuarios:
        if u["id_usuario"] == id_usuario:
            return u

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )


@app.get("/usuarios/rol/{rol}")
def obtener_usuarios_por_rol(
    rol: str,
    nombre: Optional[str] = Query(None)
):
    roles_validos = ["admin", "cliente", "bodeguero"]

    if rol not in roles_validos:
        raise HTTPException(
            status_code=400,
            detail="Rol inválido"
        )

    resultado = [
        u for u in usuarios
        if u["rol"] == rol
    ]

    if nombre:
        resultado = [
            u for u in resultado
            if nombre.lower() in u["primer_nombre"].lower()
        ]

    return resultado


@app.post("/usuarios")
def crear_usuario(usuario: Usuario):

    if not usuario.primer_nombre.strip():
        raise HTTPException(
            status_code=400,
            detail="El nombre no puede estar vacío"
        )

    if "@" not in usuario.correo:
        raise HTTPException(
            status_code=400,
            detail="El correo no es válido"
        )

    if len(usuario.telefono) < 7:
        raise HTTPException(
            status_code=400,
            detail="El teléfono debe tener mínimo 7 dígitos"
        )

    roles_validos = ["admin", "cliente", "bodeguero"]

    if usuario.rol not in roles_validos:
        raise HTTPException(
            status_code=400,
            detail="Rol inválido"
        )

    for u in usuarios:
        if u["id_usuario"] == usuario.id_usuario:
            raise HTTPException(
                status_code=400,
                detail="Ya existe un usuario con ese ID"
            )

    usuarios.append(usuario.dict())

    return {
        "mensaje": "Usuario creado exitosamente",
        "usuario": usuario
    }


@app.put("/usuarios/{id_usuario}")
def actualizar_usuario(
    id_usuario: int = Path(..., ge=1),
    datos: Usuario = ...
):

    if "@" not in datos.correo:
        raise HTTPException(
            status_code=400,
            detail="El correo no es válido"
        )

    for i, u in enumerate(usuarios):
        if u["id_usuario"] == id_usuario:
            usuarios[i] = datos.dict()

            return {
                "mensaje": "Usuario actualizado",
                "usuario": usuarios[i]
            }

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )


@app.delete("/usuarios/{id_usuario}")
def eliminar_usuario(
    id_usuario: int = Path(..., ge=1)
):

    for i, u in enumerate(usuarios):
        if u["id_usuario"] == id_usuario:

            return {
                "mensaje": "Usuario eliminado",
                "usuario": usuarios.pop(i)
            }

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )