# rutas de productos, protegidas con token

from fastapi import APIRouter, Depends

from middlewares.validacion_token import validar_token
from models.ProductoResponse import ProductoResponse
from services.productosService import listar_productos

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
