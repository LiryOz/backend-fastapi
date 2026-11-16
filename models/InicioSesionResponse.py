from pydantic import BaseModel


# lo que devuelve la api cuando el login sale bien
# incluye el token que la ui debe mandar en las rutas protegidas
class InicioSesionResponse(BaseModel):
    id: int
    email: str
    nombre: str
    apellido: str
    rol: str
    token: str
