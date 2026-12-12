# lee la configuracion desde el archivo .env que esta en la raiz del proyecto

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# carpeta raiz del proyecto, sube dos niveles desde este archivo
ROOT_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    # clave con la que se firman los tokens, es obligatoria en el .env
    SECRET_KEY: str
    ALGORITHM: str = "HS256"  # valor por defecto si no esta en el .env
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30 # valor por defecto si no esta en el .env

    # direccion de la base de datos mongodb (la entrega mongodb atlas)
    # si se deja vacia se usa una base de prueba en memoria que se borra al apagar el servidor
    MONGODB_URI: str = ""
    # nombre de la base de datos dentro de mongodb
    MONGODB_DB: str = "veterinaria_liry"

    # le dice a pydantic donde esta el .env y como leerlo
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8"
    )

# objeto unico que se importa en el resto del proyecto
settings = Settings()
