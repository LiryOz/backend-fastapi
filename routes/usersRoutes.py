# rutas de usuarios, solo para el administrador
# el token de la ui o de un vendedor recibe 403

from fastapi import APIRouter, Depends, HTTPException, status

from middlewares.validacion_token import validar_admin
from models.UsuarioRequest import UsuarioRequest
from models.UsuarioResponse import UsuarioResponse
from services.usuariosService import agregar_usuario, editar_usuario, eliminar_usuario, listar_usuarios

# dependencies hace que todas las rutas de este router pidan un token de admin
router = APIRouter(
    prefix="/api/v1/usuarios",
    tags=["usuarios"],
    dependencies=[Depends(validar_admin)],
)


# devuelve la lista de usuarios sin passwords
@router.get("", response_model=list[UsuarioResponse], summary="Listar usuarios")
def obtener_usuarios():
    return listar_usuarios()


# crea un usuario nuevo y lo devuelve con su id (sin la password)
# responde 400 si el correo ya existe o la password es muy corta
@router.post("", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED, summary="Crear usuario")
def crear_usuario(datos: UsuarioRequest):
    try:
        return agregar_usuario(datos)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


# cambia los datos del usuario con ese id
# si la password viene vacia se mantiene la anterior
@router.put("/{id}", response_model=UsuarioResponse, summary="Editar usuario")
def actualizar_usuario(id: int, datos: UsuarioRequest):
    try:
        usuario = editar_usuario(id, datos)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    if usuario is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return usuario


# elimina el usuario con ese id, responde 204 (sin contenido) si sale bien
# payload son los datos del token del admin, se usan para que no se borre a si mismo
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar usuario")
def borrar_usuario(id: int, payload: dict = Depends(validar_admin)):
    try:
        eliminado = eliminar_usuario(id, payload.get("id"))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    if not eliminado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
