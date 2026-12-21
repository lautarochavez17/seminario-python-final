from fastapi import FastAPI, HTTPException, status

from database import Medico, Paciente, Turno, db_session
from schema import (
    CreacionMedico,
    CreacionTurno,
    CreacionPaciente,
    RespuestaMedico,
    RespuestaTurno,
    RespuestaPaciente
)


app = FastAPI()

#==========1)==========
@app.get("/")
def root():

    return {"message":"Tema: 1 - DNI: 47940411"}

@app.middleware("http")
def cerrar_sesion_bd(request, call_next):
    try:
        return call_next(request)
    finally:
        db_session.remove()


@app.get("/medicos", response_model=list[RespuestaMedico])
def obtener_medicos():
    try:
        return Medico.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener los medicos: {e}",
        )


@app.post(
    "/medicos",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaMedico,
)
def crear_medico(medico_data: CreacionMedico):
    try:
        medico = Medico(
            nombre=medico_data.nombre,
            direccion=medico_data.direccion,
            telefono=medico_data.telefono,
            ciudad=medico_data.ciudad
        )

        db_session.add(medico)
        db_session.commit()
        db_session.refresh(medico)

        return medico
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el medico: {e}",
        )
    
#==========2)==========
#2.1 - Obtener un medico por ID
@app.get("/medicos/{medico_id}", response_model=RespuestaMedico)
def obtener_medico(medico_id: int):
    try:
        medico = Medico.query.get(medico_id)

        if not medico:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medico no encontrado",
            )

        return medico

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener el medico: {e}",
        )
    
#2.2 - Actualizar completamente un medico
@app.put("/medicos/{medico_id}", response_model=RespuestaMedico)
def actualizar_medico(medico_id: int, medico_data: CreacionMedico):
    try:
        medico = Medico.query.get(medico_id)

        if not medico:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medico no encontrado",
            )

        medico.nombre = medico_data.nombre
        medico.direccion = medico_data.direccion
        medico.telefono = medico_data.telefono
        medico.ciudad = medico_data.ciudad

        db_session.commit()
        db_session.refresh(medico)

        return medico

    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al actualizar el medico: {e}",
        )

#2.3 - Eliminar un medico
@app.delete("/medicos/{medico_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_medico(medico_id: int):
    try:
        medico = Medico.query.get(medico_id)

        if not medico:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medico no encontrado",
            )

        db_session.delete(medico)
        db_session.commit()

    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al eliminar el medico: {e}",
        )
    
#==========3)==========
#3.1 - Listar todos los pacientes
@app.get("/pacientes", response_model=list[RespuestaPaciente])
def obtener_pacientes():
    try:
        return Paciente.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener los pacientes: {e}",
        )
    
#3.2 - Obtener un paciente por ID
@app.get("/pacientes/{paciente_id}", response_model=RespuestaPaciente)
def obtener_paciente(paciente_id: int):
    try:
        paciente = Paciente.query.get(paciente_id)

        if not paciente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Paciente no encontrado",
            )

        return paciente

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener el paciente: {e}",
        )
    
#3.3 - Crear un nuevo paciente
@app.post(
    "/pacientes",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaPaciente,
)
def crear_paciente(paciente_data: CreacionPaciente):
    try:
        paciente = Paciente(
            nombre=paciente_data.nombre,
            nacionalidad=paciente_data.nacionalidad,
            email=paciente_data.email
        )

        db_session.add(paciente)
        db_session.commit()
        db_session.refresh(paciente)

        return paciente
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el paciente: {e}",
        )


@app.get("/turnos", response_model=list[RespuestaTurno])
def obtener_turnos():
    try:
        return Turno.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener los turnos: {e}",
        )


@app.get("/turnos/{turno_id}", response_model=RespuestaTurno)
def obtener_turno(turno_id: int):
    try:
        turno = Turno.query.get(turno_id)

        if not turno:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Turno no encontrado",
            )

        return turno
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener el turno con ID {turno_id}: {e}",
        )


@app.post(
    "/turnos",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaTurno,
)
def crear_turno(turno_data: CreacionTurno):
    try:

        medico = Medico.query.get(turno_data.medico_id)
        
        if not medico:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medico no encontrado",
            )
        
        paciente = Paciente.query.get(turno_data.paciente_id)
        
        if not paciente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Paciente no encontrado",
            )

        turno = Turno(
            medico_id=turno_data.medico_id,
            paciente_id=turno_data.paciente_id,
            fecha=turno_data.fecha, #formato YYYY-MM-DD (2000-01-01)
            hora=turno_data.hora #formato HH:MM:SS (00:00:00)
        )

        db_session.add(turno)
        db_session.commit()
        db_session.refresh(turno)

        return turno
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el turno: {e}",
        )


@app.put("/turnos/{turno_id}", response_model=RespuestaTurno)
def actualizar_turno(turno_id: int, turno_data: CreacionTurno):
    try:
        turno = Turno.query.get(turno_id)

        if not turno:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Turno no encontrado",
            )

        medico = Medico.query.get(turno_data.medico_id)

        if not medico:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medico no encontrado",
            )
        
        paciente = Paciente.query.get(turno_data.paciente_id)

        if not paciente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Paciente no encontrado",
            )

        turno.medico_id = turno_data.medico_id
        turno.paciente_id = turno_data.medico_id
        turno.fecha = turno_data.fecha
        turno.hora = turno_data.hora

        db_session.commit()
        db_session.refresh(turno)

        return turno
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar actualizar el turno con ID {turno_id}: {e}",
        )


@app.delete("/turnos/{turno_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_turno(turno_id: int):
    try:
        turno = Turno.query.get(turno_id)

        if not turno:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Turno no encontrado",
            )

        db_session.delete(turno)
        db_session.commit()

        return {"detail": "Turno eliminado correctamente"}
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar eliminar el turno con ID {turno_id}: {e}",
        )
    
#==========4)==========
#4.1 - Traer todos los turnos de un medico determinado
@app.get("/medicos/{medico}/turnos", response_model=list[RespuestaTurno])
def obtener_turnos_de_medico(medico_id: int):
    try:
        medico_encontrado = Medico.query.get(medico_id)
        if not medico_encontrado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medico no encontrado",
            )

        turnos = Turno.query.filter_by(medico_id=medico_id).all()

        return turnos
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener los turnos de un medico: {e}",
        )
    
#4.2 - Traer todos los turnos de un paciente determinado
@app.get("/pacientes/{paciente}/turnos", response_model=list[RespuestaTurno])
def obtener_turnos_de_paciente(paciente_id: int):
    try:
        paciente_encontrado = Paciente.query.get(paciente_id)
        if not paciente_encontrado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Paciente no encontrado",
            )

        turnos = Turno.query.filter_by(paciente_id=paciente_id).all()

        return turnos
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener los turnos de un paciente: {e}",
        )