# logica de productos: listar, agregar, editar y eliminar

from repositories.productosRepository import (
    actualizar_producto,
    borrar_producto,
    buscar_producto_por_id,
    guardar_producto,
    obtener_productos,
    siguiente_id,
)

def listar_productos():
    return obtener_productos()

def agregar_producto(datos):
    # pasa los datos del formulario a diccionario
    nuevo_producto = datos.model_dump()
    # el id lo asigna el backend para que no se repita
    nuevo_producto["id"] = siguiente_id()
    return guardar_producto(nuevo_producto)

# devuelve el producto editado o None si no existe
def editar_producto(id: int, datos):
    producto = buscar_producto_por_id(id)
    if producto is None:
        return None
    # cambia los datos del producto por los nuevos
    producto["nombre"] = datos.nombre
    producto["descripcion"] = datos.descripcion
    producto["precio"] = datos.precio
    producto["imagen"] = datos.imagen
    # guarda los cambios en la base de datos
    return actualizar_producto(producto)

# devuelve True si se elimino o False si no existia
def eliminar_producto(id: int):
    producto = buscar_producto_por_id(id)
    if producto is None:
        return False
    borrar_producto(producto)
    return True