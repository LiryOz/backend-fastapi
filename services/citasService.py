# logica de citas, prepara los datos antes de guardarlos

from datetime import datetime, timezone

from repositories.citasRepository import (
    borrar_cita,
    buscar_cita_por_id,
    guardar_cita,
    obtener_citas,
    siguiente_id,
)


def listar_citas():
    return obtener_citas()


def agregar_cita(datos):
    # pasa los datos del formulario a diccionario
    nueva_cita = datos.model_dump()

    # la fecha llega como date y se guarda como texto aaaa-mm-dd
    nueva_cita["fechaCita"] = datos.fechaCita.isoformat()

    # el id lo asigna el backend para que no se repita
    nueva_cita["id"] = siguiente_id()

    # guarda la hora en que se creo la cita con el mismo formato del front
    ahora = datetime.now(timezone.utc)
    nueva_cita["creadaEn"] = ahora.strftime("%Y-%m-%dT%H:%M:%S.") + f"{ahora.microsecond // 1000:03d}Z"

    return guardar_cita(nueva_cita)


# devuelve True si se elimino o False si no existia
def eliminar_cita(id: int):
    cita = buscar_cita_por_id(id)
    if cita is None:
        return False
    borrar_cita(cita)
    return True
