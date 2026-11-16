# rutas de usuarios, protegidas con token

from fastapi import APIRouter, Depends

from middlewares.validacion_token import validar_token
from models.UsuarioResponse import UsuarioResponse
from repositories.usersRepository import obtener_usuarios as buscar_usuarios

# dependencies hace que todas las rutas de este router pidan token
router = APIRouter(
    prefix="/api/v1/usuarios",
    tags=["usuarios"],
    dependencies=[Depends(validar_token)],
)

# devuelve la lista de usuarios sin passwords
@router.get("", response_model=list[UsuarioResponse])
def obtener_usuarios():
    return buscar_usuarios()
