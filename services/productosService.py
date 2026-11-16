# logica de productos, por ahora solo pide la lista al repositorio

from repositories.productosRepository import obtener_productos


def listar_productos():
    return obtener_productos()
