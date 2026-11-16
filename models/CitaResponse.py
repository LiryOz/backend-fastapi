from pydantic import BaseModel


# forma en que se devuelve cada cita a la ui
class CitaResponse(BaseModel):
    id: int
    nombreDueño: str
    nombrePaciente: str
    especiePaciente: str
    fechaCita: str
    motivo: str
    creadaEn: str
