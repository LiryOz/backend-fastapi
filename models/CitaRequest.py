from datetime import date

from pydantic import BaseModel, Field


# datos que manda el formulario para pedir una hora
# el id y la fecha de creacion no se piden porque los pone el backend
class CitaRequest(BaseModel):
    nombreDueño: str = Field(min_length=1)
    nombrePaciente: str = Field(min_length=1)
    especiePaciente: str = Field(min_length=1)
    fechaCita: date
    # el motivo es opcional en el formulario
    motivo: str = ""
