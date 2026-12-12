# acceso a la coleccion "usuarios" de mongodb
# los datos de ejemplo estan en config/datosIniciales.py

from config.database import coleccion_usuarios, sin_id_mongo
from config.database import siguiente_id as siguiente_id_de


# deja solo los datos que se muestran en el listado, sin la password
def usuario_para_listado(usuario):
    return {
        "id": usuario["id"],
        "nombre": usuario["nombre"],
        "apellido": usuario["apellido"],
        "correo": usuario["email"],
        "rol": usuario["rol"],
        "estado": usuario["estado"],
    }


# devuelve los usuarios normales, sin las cuentas de servicio
def obtener_usuarios():
    lista = []
    for usuario in coleccion_usuarios.find({}, sin_id_mongo).sort("id", 1):
        # la cuenta de servicio de la ui no se muestra
        if usuario.get("es_servicio", False):
            continue
        lista.append(usuario_para_listado(usuario))
    return lista


# busca un usuario por su correo, devuelve None si no existe
# se usa para no crear dos usuarios con el mismo correo
def buscar_usuario_por_correo(correo: str):
    return coleccion_usuarios.find_one({"email": correo}, sin_id_mongo)


# devuelve el id que le toca al proximo usuario
def siguiente_id():
    return siguiente_id_de(coleccion_usuarios)


# guarda un usuario nuevo
def guardar_usuario(usuario):
    # se guarda una copia porque mongodb le agrega "_id" al diccionario
    coleccion_usuarios.insert_one(dict(usuario))
    return usuario


# reemplaza los datos guardados del usuario por los nuevos
def actualizar_usuario(usuario):
    coleccion_usuarios.replace_one({"id": usuario["id"]}, usuario)
    return usuario


# borra el usuario de la coleccion
def borrar_usuario(usuario):
    coleccion_usuarios.delete_one({"id": usuario["id"]})


# busca un usuario por su id, devuelve None si no existe
# se usa al renovar el token para revisar que el usuario siga existiendo
def buscar_usuario_por_id(id: int):
    return coleccion_usuarios.find_one({"id": id}, sin_id_mongo)


# busca el usuario que tenga ese correo y esa password, o None si no hay
def buscar_usuario_por_email_y_password(email: str, password: str):
    return coleccion_usuarios.find_one({"email": email, "password": password}, sin_id_mongo)
