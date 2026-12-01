from pydantic import BaseModel, Field


# datos que manda el vendedor para crear o editar un producto
# el id no se pide porque lo pone el backend
class ProductoRequest(BaseModel):
    nombre: str = Field(min_length=1)
    descripcion: str = Field(min_length=1)
    # el precio no puede ser negativo
    precio: int = Field(ge=0)
    # si no se manda imagen se usa el logo de la tienda
    imagen: str = "/Logo.png"
