# acceso a la coleccion "citas" de mongodb
# los datos de ejemplo estan en config/datosIniciales.py

from config.database import coleccion_citas, sin_id_mongo
from config.database import siguiente_id as siguiente_id_de


# devuelve todas las citas ordenadas por id
def obtener_citas():
    return list(coleccion_citas.find({}, sin_id_mongo).sort("id", 1))


# devuelve el id que le toca a la proxima cita
def siguiente_id():
    return siguiente_id_de(coleccion_citas)


# guarda una cita nueva
def guardar_cita(cita):
    # se guarda una copia porque mongodb le agrega "_id" al diccionario
    coleccion_citas.insert_one(dict(cita))
    return cita


# busca una cita por su id, devuelve None si no existe
def buscar_cita_por_id(id: int):
    return coleccion_citas.find_one({"id": id}, sin_id_mongo)


# borra la cita de la coleccion
def borrar_cita(cita):
    coleccion_citas.delete_one({"id": cita["id"]})
