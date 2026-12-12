# rutas de citas, protegidas con token
# agendar: cualquier token valido (la ui tambien, para que el formulario funcione sin login)
# ver y eliminar: solo el admin, porque las citas tienen datos personales de los tutores

from fastapi import APIRouter, Depends, HTTPException, status

from middlewares.validacion_token import validar_admin, validar_token
from models.CitaRequest import CitaRequest
from models.CitaResponse import CitaResponse
from services.citasService import agregar_cita, eliminar_cita, listar_citas

router = APIRouter(
    prefix="/api/v1/citas",
    tags=["citas"],
    dependencies=[Depends(validar_token)],
)

# devuelve todas las citas agendadas, solo para el admin
@router.get("", response_model=list[CitaResponse], dependencies=[Depends(validar_admin)])
def obtener_citas():
    return listar_citas()

# agrega una cita nueva y la devuelve con su id
# si faltan datos o vienen mal fastapi responde 422 solo
@router.post("", response_model=CitaResponse, status_code=status.HTTP_201_CREATED)
def crear_cita(datos: CitaRequest):
    return agregar_cita(datos)

# elimina la cita con ese id, responde 204 (sin contenido) si sale bien
# validar_admin revisa que el token sea de un administrador
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(validar_admin)])
def borrar_cita(id: int):
    if not eliminar_cita(id):
        # si no existe una cita con ese id se responde 404
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cita no encontrada")
