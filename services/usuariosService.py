# logica de usuarios: listar, crear, editar y eliminar
# si algo no se puede hacer se lanza ValueError con el mensaje y la ruta responde 400

from repositories.usersRepository import (
    actualizar_usuario,
    borrar_usuario,
    buscar_usuario_por_correo,
    buscar_usuario_por_id,
    guardar_usuario,
    obtener_usuarios,
    siguiente_id,
    usuario_para_listado,
)

# largo minimo de la password
largo_minimo_password = 4

def listar_usuarios():
    return obtener_usuarios()

# busca un usuario que se pueda editar o eliminar
# la cuenta de servicio de la ui no se puede tocar, por eso se trata como si no existiera
def buscar_usuario_editable(id: int):
    usuario = buscar_usuario_por_id(id)
    if usuario is None:
        return None
    if usuario.get("es_servicio", False):
        return None
    return usuario

def agregar_usuario(datos):
    # el correo se guarda sin espacios y en minusculas, igual que en el login
    correo = datos.correo.strip().lower()

    if buscar_usuario_por_correo(correo) is not None:
        raise ValueError("Ya existe un usuario con ese correo")

    if len(datos.password) < largo_minimo_password:
        raise ValueError("La contraseña debe tener al menos 4 caracteres")

    nuevo_usuario = {
        "id": siguiente_id(),
        "nombre": datos.nombre,
        "apellido": datos.apellido,
        "email": correo,
        "password": datos.password,
        "rol": datos.rol,
        "estado": datos.estado,
    }
    guardar_usuario(nuevo_usuario)
    # se devuelve sin la password
    return usuario_para_listado(nuevo_usuario)

# devuelve el usuario editado o None si no existe
def editar_usuario(id: int, datos):
    usuario = buscar_usuario_editable(id)
    if usuario is None:
        return None

    correo = datos.correo.strip().lower()

    # el correo puede quedar igual, pero no puede ser el de otro usuario
    otro_usuario = buscar_usuario_por_correo(correo)
    if otro_usuario is not None and otro_usuario["id"] != id:
        raise ValueError("Ya existe un usuario con ese correo")

    # la password solo se cambia si se escribio una nueva
    if datos.password != "":
        if len(datos.password) < largo_minimo_password:
            raise ValueError("La contraseña debe tener al menos 4 caracteres")
        usuario["password"] = datos.password

    usuario["nombre"] = datos.nombre
    usuario["apellido"] = datos.apellido
    usuario["email"] = correo
    usuario["rol"] = datos.rol
    usuario["estado"] = datos.estado
    # guarda los cambios en la base de datos
    actualizar_usuario(usuario)
    return usuario_para_listado(usuario)

# devuelve True si se elimino o False si no existia
# id_admin es el id del administrador que hace la peticion (viene en su token)
def eliminar_usuario(id: int, id_admin: int):
    if id == id_admin:
        raise ValueError("No puedes eliminar tu propia cuenta")

    usuario = buscar_usuario_editable(id)
    if usuario is None:
        return False

    borrar_usuario(usuario)
    return True
