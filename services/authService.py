# logica del inicio de sesion y de la renovacion del token

from repositories.usersRepository import buscar_usuario_por_email_y_password, buscar_usuario_por_id
from utils.jwtUtils import crear_token_jwt


# arma la respuesta del login: los datos del usuario (sin la password) mas un token nuevo
def _armar_sesion(usuario: dict):
    datos_usuario = {
        "id": usuario["id"],
        "email": usuario["email"],
        "nombre": usuario["nombre"],
        "apellido": usuario["apellido"],
        "rol": usuario["rol"],
    }
    # crea el token con esos datos adentro y lo agrega a la respuesta
    datos_usuario["token"] = crear_token_jwt(data=datos_usuario)
    return datos_usuario


def iniciar_sesion(email: str, password: str):
    # busca un usuario que tenga ese email y esa password
    usuario = buscar_usuario_por_email_y_password(email, password)
    if usuario is None:
        raise Exception("Credenciales inválidas")
    # un usuario marcado como Inactivo por el administrador no puede entrar
    if usuario["estado"] != "Activo":
        raise Exception("La cuenta está inactiva")
    return _armar_sesion(usuario)


# recibe los datos de un token que todavia es valido y entrega uno nuevo con 30 minutos mas
# se vuelve a buscar el usuario para no renovar el token de alguien que ya no existe
def renovar_sesion(payload: dict):
    usuario = buscar_usuario_por_id(payload.get("id"))
    if usuario is None:
        raise Exception("El usuario del token ya no existe")
    if usuario["estado"] != "Activo":
        raise Exception("La cuenta está inactiva")
    return _armar_sesion(usuario)
