# lista en memoria con los usuarios del sistema
# se reinicia cada vez que se levanta el servidor
usuarios = [
    {
        "id": 1,
        "nombre": "Admin Principal",
        "apellido": "",
        "email": "admin@liry.cl",
        "password": "H0clFnDwxx31Q35VhXbq",
        "rol": "admin",
        "estado": "Activo",
    },
    {
        "id": 2,
        "nombre": "Elva Lazo",
        "apellido": "",
        "email": "vendedor1@liry.cl",
        "password": "mxXKNfKpHLHf6He5T1EF",
        "rol": "vendedor",
        "estado": "Activo",
    },
    {
        "id": 3,
        "nombre": "Liry La Brijida",
        "apellido": "Pozo Palma",
        "email": "vendedor2@liry.cl",
        "password": "WuFW9PXtLtrZvY78tfwJ",
        "rol": "vendedor",
        "estado": "Inactivo",
    },
    {
        "id": 4,
        "nombre": "Aquiles Bailo",
        "apellido": "",
        "email": "admin2@liry.cl",
        "password": "hMwNuMUn0BqPWZ3tHUpl",
        "rol": "admin",
        "estado": "Activo",
    },
    {
        "id": 5,
        "nombre": "UI-veterinaria",
        "apellido": "",
        "email": "ui@liry.cl",
        "password": "ui-local-dev-2026-dejen-mimir",
        "rol": "ui",
        "estado": "Activo",
        # marca que es una cuenta de servicio y no se muestra en el listado
        "es_servicio": True,
    },
]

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
    for usuario in usuarios:
        # la cuenta de servicio de la ui no se muestra
        if usuario.get("es_servicio", False):
            continue
        lista.append(usuario_para_listado(usuario))
    return lista


# busca un usuario por su correo, devuelve None si no existe
# se usa para no crear dos usuarios con el mismo correo
def buscar_usuario_por_correo(correo: str):
    for usuario in usuarios:
        if usuario["email"] == correo:
            return usuario
    return None


# busca el id mas alto y le suma uno
def siguiente_id():
    id_mayor = 0
    for usuario in usuarios:
        if usuario["id"] > id_mayor:
            id_mayor = usuario["id"]
    return id_mayor + 1


# agrega un usuario nuevo al final de la lista
def guardar_usuario(usuario):
    usuarios.append(usuario)
    return usuario


# saca un usuario de la lista
def borrar_usuario(usuario):
    usuarios.remove(usuario)


# busca un usuario por su id, devuelve None si no existe
# se usa al renovar el token para revisar que el usuario siga existiendo
def buscar_usuario_por_id(id: int):
    for usuario in usuarios:
        if usuario["id"] == id:
            return usuario
    return None


# recorre la lista y devuelve el usuario que coincida, o None si no hay
def buscar_usuario_por_email_y_password(email: str, password: str):
    for usuario in usuarios:
        if usuario["email"] == email and usuario["password"] == password:
            return usuario
    return None
