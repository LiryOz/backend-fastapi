# acceso a la coleccion "productos" de mongodb
# los datos de ejemplo estan en config/datosIniciales.py

from config.database import coleccion_productos, sin_id_mongo
from config.database import siguiente_id as siguiente_id_de


# devuelve todos los productos ordenados por id
def obtener_productos():
    return list(coleccion_productos.find({}, sin_id_mongo).sort("id", 1))


# busca un producto por su id, devuelve None si no existe
def buscar_producto_por_id(id: int):
    return coleccion_productos.find_one({"id": id}, sin_id_mongo)


# devuelve el id que le toca al proximo producto
def siguiente_id():
    return siguiente_id_de(coleccion_productos)


# guarda un producto nuevo
def guardar_producto(producto):
    # se guarda una copia porque mongodb le agrega "_id" al diccionario
    coleccion_productos.insert_one(dict(producto))
    return producto


# reemplaza los datos guardados del producto por los nuevos
def actualizar_producto(producto):
    coleccion_productos.replace_one({"id": producto["id"]}, producto)
    return producto


# borra el producto de la coleccion
def borrar_producto(producto):
    coleccion_productos.delete_one({"id": producto["id"]})
