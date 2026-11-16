from pydantic import BaseModel

# datos que manda la ui para iniciar sesion
class CredencialesUsuario(BaseModel):
    email: str
    password: str
