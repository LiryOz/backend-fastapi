# rutas para iniciar sesion, son publicas porque aqui se obtiene el token

from fastapi import APIRouter, HTTPException, status

from models.CredencialesUsuario import CredencialesUsuario
from models.InicioSesionResponse import InicioSesionResponse
from services.authService import iniciar_sesion

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["auth"],
)

# recibe email y password y si son correctos devuelve el usuario con su token
@router.post("/iniciar-sesion", response_model=InicioSesionResponse)
def iniciar_sesion_usuario(credenciales: CredencialesUsuario):
    try:
        respuesta_login = iniciar_sesion(credenciales.email, credenciales.password)
        return respuesta_login
    except Exception as e:
        # si el servicio lanza error se responde 401 con el mensaje
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )
