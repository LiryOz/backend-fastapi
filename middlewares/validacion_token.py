# revisa que las llamadas a rutas protegidas traigan un token valido

from typing import Any

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jwt
from config.settings import settings

# saca el token del header authorization: bearer <token>
# tokenUrl indica en /docs cual es la ruta para iniciar sesion
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/iniciar-sesion")

# se usa como dependencia en los routers que necesitan login
# si el token esta bien devuelve los datos que trae adentro
def validar_token(token: str = Depends(oauth2_scheme)) -> dict[str, Any]:
    try:
        # jwt.decode verifica la firma y tambien revisa la expiracion (exp)
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    except jwt.ExpiredSignatureError:
        # el token era valido pero ya paso su tiempo
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El token ha expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.PyJWTError:
        # cualquier otro problema, por ejemplo firma mala o token roto
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No se pudieron validar las credenciales",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return payload
