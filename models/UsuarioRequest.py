from typing import Literal

from pydantic import BaseModel, Field


# datos que manda el administrador para crear o editar un usuario
# el id no se pide porque lo pone el backend
class UsuarioRequest(BaseModel):
    nombre: str = Field(min_length=1)
    # el apellido es opcional
    apellido: str = ""
    # correo con el que el usuario inicia sesion, no se puede repetir
    correo: str = Field(min_length=3)
    # al crear es obligatoria (minimo 4 caracteres)
    # al editar se puede dejar vacia y se mantiene la password anterior
    password: str = ""
    # Literal hace que solo se acepten estos valores (si no, fastapi responde 422)
    rol: Literal["admin", "vendedor"]
    estado: Literal["Activo", "Inactivo"] = "Activo"
