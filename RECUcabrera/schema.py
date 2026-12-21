from pydantic import BaseModel, ConfigDict
from datetime import date, time


class CreacionMedico(BaseModel):
    nombre: str
    direccion: str
    telefono: str
    ciudad: str


class RespuestaMedico(BaseModel):
    id: int
    nombre: str
    direccion: str
    telefono: str
    ciudad: str

    model_config = ConfigDict(from_attributes=True)

class CreacionPaciente(BaseModel):
    nombre: str
    nacionalidad: str
    email: str

class RespuestaPaciente(BaseModel):
    id: int
    nombre: str
    nacionalidad: str
    email: str

    model_config = ConfigDict(from_attributes=True)

class CreacionTurno(BaseModel):
    fecha: date
    hora: time
    medico_id: int
    paciente_id: int


class RespuestaTurno(BaseModel):
    id: int
    fecha: date
    hora: time
    medico: RespuestaMedico
    paciente: RespuestaPaciente

    model_config = ConfigDict(from_attributes=True)


