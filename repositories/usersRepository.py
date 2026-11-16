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
def _obtener_usuario_listado(usuario):
    return {
        "id": usuario["id"],
        "nombre": usuario["nombre"],
        "correo": usuario["email"],
        "rol": usuario["rol"],
        "estado": usuario["estado"],
    }


# devuelve los usuarios normales, sin las cuentas de servicio
def obtener_usuarios():
    return [
        _obtener_usuario_listado(usuario)
        for usuario in usuarios
        if not usuario.get("es_servicio", False)
    ]


# recorre la lista y devuelve el usuario que coincida, o None si no hay
def buscar_usuario_por_email_y_password(email: str, password: str):
    for usuario in usuarios:
        if usuario["email"] == email and usuario["password"] == password:
            return usuario
    return None
