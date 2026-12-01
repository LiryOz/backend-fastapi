# lista en memoria con tres citas de ejemplo
# se reinicia cada vez que se levanta el servidor
citas = [
    {
        "id": 1,
        "nombreDueño": "Paola Pozo",
        "nombrePaciente": "Liry la Brijida",
        "especiePaciente": "Gato",
        "fechaCita": "2026-10-20",
        "motivo": "Control general",
        "creadaEn": "2026-10-18T10:00:00.000Z",
    },
    {
        "id": 2,
        "nombreDueño": "Aquiles Bailo",
        "nombrePaciente": "Chocolo",
        "especiePaciente": "Perro",
        "fechaCita": "2026-10-21",
        "motivo": "Vacunacion",
        "creadaEn": "2026-10-18T11:30:00.000Z",
    },
    {
        "id": 3,
        "nombreDueño": "Sofia Rojas",
        "nombrePaciente": "Stalin",
        "especiePaciente": "Gato",
        "fechaCita": "2026-10-22",
        "motivo": "Revision",
        "creadaEn": "2026-10-18T12:15:00.000Z",
    },
]


def obtener_citas():
    return citas


# busca el id mas alto y le suma uno
# si la lista esta vacia parte desde 1
def siguiente_id():
    id_mayor = 0
    for cita in citas:
        if cita["id"] > id_mayor:
            id_mayor = cita["id"]
    return id_mayor + 1


def guardar_cita(cita):
    citas.append(cita)
    return cita


# busca una cita por su id, devuelve None si no existe
def buscar_cita_por_id(id: int):
    for cita in citas:
        if cita["id"] == id:
            return cita
    return None


# saca una cita de la lista
def borrar_cita(cita):
    citas.remove(cita)
