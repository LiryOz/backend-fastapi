# rutas de productos, protegidas con token
# ver la lista: cualquier token valido (la ui, admin o vendedor)
# agregar, editar y eliminar: solo vendedor o admin

from fastapi import APIRouter, Depends, HTTPException, status

from middlewares.validacion_token import validar_token, validar_vendedor
from models.ProductoRequest import ProductoRequest
from models.ProductoResponse import ProductoResponse
from services.productosService import (
    agregar_producto,
    editar_producto,
    eliminar_producto,
    listar_productos,
)

# dependencies hace que todas las rutas de este router pidan token
router = APIRouter(
    prefix="/api/v1/productos",
    tags=["productos"],
    dependencies=[Depends(validar_token)],
)

# devuelve todos los productos
@router.get("", response_model=list[ProductoResponse])
def obtener_productos():
    return listar_productos()


# agrega un producto nuevo y lo devuelve con su id
# validar_vendedor revisa que el token sea de un vendedor o admin
@router.post(
    "",
    response_model=ProductoResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(validar_vendedor)],
)
def crear_producto(datos: ProductoRequest):
    return agregar_producto(datos)


# cambia los datos del producto con ese id
@router.put("/{id}", response_model=ProductoResponse, dependencies=[Depends(validar_vendedor)])
def actualizar_producto(id: int, datos: ProductoRequest):
    producto = editar_producto(id, datos)
    if producto is None:
        # si no existe un producto con ese id se responde 404
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return producto


# elimina el producto con ese id, responde 204 (sin contenido) si sale bien
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(validar_vendedor)])
def borrar_producto(id: int):
    if not eliminar_producto(id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
