# funciones de ayuda para crear tokens jwt

from datetime import datetime, timedelta, timezone
from typing import Optional
from config.settings import settings
import jwt

# recibe los datos del usuario y devuelve un token firmado
# expires_delta permite cambiar la duracion, si no se usa la del .env
def crear_token_jwt(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    # copia los datos para no modificar el diccionario original
    to_encode = data.copy()

    # calcula cuando vence el token usando la hora utc
    expire = datetime.now(timezone.utc) + (
        expires_delta if expires_delta else timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    # agrega la fecha de vencimiento y firma el token con la clave secreta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
