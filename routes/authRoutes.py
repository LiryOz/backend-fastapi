# rutas para iniciar sesion y renovar el token
# iniciar-sesion es publica porque aqui se obtiene el token
# renovar-token pide un token que todavia sea valido

from fastapi import APIRouter, Depends, HTTPException, status

from middlewares.validacion_token import validar_token
from models.CredencialesUsuario import CredencialesUsuario
from models.InicioSesionResponse import InicioSesionResponse
from services.authService import iniciar_sesion, renovar_sesion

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


# recibe un token que todavia no vence (en el header Authorization) y devuelve uno nuevo
# la ui lo llama cuando al token le quedan pocos minutos, asi la sesion no se corta
# si el token ya vencio validar_token responde 401 y hay que iniciar sesion de nuevo
@router.post("/renovar-token", response_model=InicioSesionResponse)
def renovar_token(payload: dict = Depends(validar_token)):
    try:
        return renovar_sesion(payload)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )
