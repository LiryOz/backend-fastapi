from pydantic import BaseModel


# forma en que se muestra cada usuario en el listado
# no incluye la password para no exponerla
class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    apellido: str = ""
    correo: str
    rol: str
    estado: str
