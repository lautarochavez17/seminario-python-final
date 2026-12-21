from pydantic import BaseModel, ConfigDict
from datetime import date, time


class CreacionVehiculo(BaseModel):
    marca: str
    modelo: str
    patente: str
    anio: int


class RespuestaVehiculo(BaseModel):
    id: int
    marca: str
    modelo: str
    patente: str
    anio: int

    model_config = ConfigDict(from_attributes=True)


class CreacionVenta(BaseModel):
    fecha: date
    hora: time
    precio: int
    vehiculo_id: int
    cliente_id: int


class RespuestaCliente(BaseModel):
    id: int
    nombre: str
    nacionalidad: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class RespuestaVenta(BaseModel):
    id: int
    fecha: date
    hora: time
    precio: int
    vehiculo: RespuestaVehiculo
    cliente: RespuestaCliente

class CreacionCliente(BaseModel):
    nombre: str
    nacionalidad: str
    email: str

