# conexion con la base de datos mongodb
# los repositorios importan desde aqui las colecciones (las "tablas" de mongodb)

import certifi
import mongomock
from pymongo import MongoClient

from config.settings import settings

# si hay una direccion en MONGODB_URI se conecta a mongodb de verdad (por ejemplo atlas)
# si no hay, usa mongomock: una base falsa en memoria que funciona igual que mongodb
# pero que se borra cada vez que se apaga el servidor (sirve para probar sin internet)
if settings.MONGODB_URI != "":
    # tlsCAFile evita errores de certificado al conectarse a atlas desde windows
    cliente = MongoClient(settings.MONGODB_URI, tlsCAFile=certifi.where())
else:
    cliente = mongomock.MongoClient()

# base de datos de la veterinaria
base_de_datos = cliente[settings.MONGODB_DB]

# una coleccion por cada tipo de dato
coleccion_usuarios = base_de_datos["usuarios"]
coleccion_productos = base_de_datos["productos"]
coleccion_citas = base_de_datos["citas"]


# devuelve el id mas alto de una coleccion mas uno
# se ordena por id de mayor a menor y se toma el primero
# si la coleccion esta vacia parte desde 1
def siguiente_id(coleccion):
    ultimo = coleccion.find_one({}, sort=[("id", -1)])
    if ultimo is None:
        return 1
    return ultimo["id"] + 1


# mongodb agrega a cada documento un campo "_id" propio
# este proyecto usa su propio "id" numerico, asi que "_id" se saca antes de devolver los datos
sin_id_mongo = {"_id": 0}
