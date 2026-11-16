from pydantic import BaseModel


# forma en que se devuelve cada producto a la ui
class ProductoResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str
    precio: int
    imagen: str
