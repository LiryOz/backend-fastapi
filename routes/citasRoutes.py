# rutas de citas, son publicas para que el formulario funcione sin login

from fastapi import APIRouter, Depends, status

from middlewares.validacion_token import validar_token
from models.CitaRequest import CitaRequest
from models.CitaResponse import CitaResponse
from services.citasService import agregar_cita, listar_citas

router = APIRouter(
    prefix="/api/v1/citas",
    tags=["citas"],
    dependencies=[Depends(validar_token)],
)

# devuelve todas las citas agendadas
@router.get("", response_model=list[CitaResponse])
def obtener_citas():
    return listar_citas()

# agrega una cita nueva y la devuelve con su id
# si faltan datos o vienen mal fastapi responde 422 solo
@router.post("", response_model=CitaResponse, status_code=status.HTTP_201_CREATED)
def crear_cita(datos: CitaRequest):
    return agregar_cita(datos)
