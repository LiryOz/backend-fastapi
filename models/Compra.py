from pydantic import BaseModel, Field


# un producto del carrito: solo se manda el id y cuantas unidades
# el precio no se manda porque el backend lo saca de su lista de productos
class ProductoCarrito(BaseModel):
    id: int
    cantidad: int = Field(ge=1)


# datos que manda la ui para generar el link de pago de webpay
class Compra(BaseModel):
    # identificador unico de la compra (maximo 26 caracteres en webpay)
    ordenDeCompra: str = Field(min_length=1, max_length=26)
    # identificador de la sesion del usuario que compra
    idSesion: str = Field(min_length=1, max_length=61)
    # productos que hay en el carrito
    productos: list[ProductoCarrito] = Field(min_length=1)
    # pagina de la ui a la que webpay vuelve despues de pagar
    urlRetorno: str
