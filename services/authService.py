# logica del inicio de sesion

from repositories.usersRepository import buscar_usuario_por_email_y_password
from utils.jwtUtils import crear_token_jwt


def iniciar_sesion(email: str, password: str):
    # busca un usuario que tenga ese email y esa password
    usuario = buscar_usuario_por_email_y_password(email, password)
    if usuario is None:
        raise Exception("Credenciales inválidas")
    # arma los datos que van dentro del token, sin la password
    datos_usuario = {
        "id": usuario["id"],
        "email": usuario["email"],
        "nombre": usuario["nombre"],
        "apellido": usuario["apellido"],
        "rol": usuario["rol"],
    }
    # crea el token y lo agrega a la respuesta
    token = crear_token_jwt(data=datos_usuario)
    datos_usuario["token"] = token
    return datos_usuario
