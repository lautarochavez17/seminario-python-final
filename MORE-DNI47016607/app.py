from fastapi import FastAPI, HTTPException, status

from database import Cliente, Vehiculo, Venta, db_session
from schema import (
    CreacionCliente,
    CreacionVehiculo,
    CreacionVenta,
    RespuestaCliente,
    RespuestaVehiculo,
    RespuestaVenta,
)


app = FastAPI()


@app.middleware("http")
def cerrar_sesion_bd(request, call_next):
    try:
        return call_next(request)
    finally:
        db_session.remove()


@app.get("/health")
def health_check():
    return {"status": "ok"}

'ACA LA OBTENCION DE TODOS LOS VEHICULOS'
@app.get("/vehiculos", response_model=list[RespuestaVehiculo])
def obtener_vehiculos():
    try:
        return Vehiculo.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener los vehiculos: {e}",
        )

'ACA LA OBTENCION DE UN VEHICULO POR ID'
@app.get("/vehiculos/{vehiculo_id}", response_model=RespuestaVehiculo)
def obtener_vehiculo(vehiculo_id: int):
    try:
        vehiculo = Vehiculo.query.get(vehiculo_id)

        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehiculo no encontrado",
            )

        return vehiculo
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener el vehiculo con ID {vehiculo_id}: {e}",
        )


'ACA LA OBTENCION DE TODAS LAS VENTAS DE UN VEHICULO'
@app.get("/vehiculos/{vehiculo_id}/ventas", response_model=list[RespuestaVenta])
def obtener_ventas_por_vehiculo(vehiculo_id: int):
    try:
        vehiculo = Vehiculo.query.get(vehiculo_id)

        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehiculo no encontrado",
            )

        return Venta.query.filter_by(vehiculo_id=vehiculo_id).all()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener las ventas del vehiculo con ID {vehiculo_id}: {e}",
        )


@app.post(
    "/vehiculos",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaVehiculo,
)
def crear_vehiculo(vehiculo_data: CreacionVehiculo):
    try:
        vehiculo = Vehiculo(
            marca=vehiculo_data.marca,
            modelo=vehiculo_data.modelo,
            patente=vehiculo_data.patente,
            anio=vehiculo_data.anio
        )

        db_session.add(vehiculo)
        db_session.commit()
        db_session.refresh(vehiculo)

        return vehiculo
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el vehiculo: {e}",
        )

'ACA LA ACTUALIZACION DEL VEHICULO'
@app.put("/vehiculos/{vehiculo_id}", response_model=RespuestaVehiculo)
def actualizar_vehiculo(vehiculo_id: int, vehiculo_data: CreacionVehiculo):
    try:
        vehiculo = Vehiculo.query.get(vehiculo_id)

        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehiculo no encontrado",
            )

        vehiculo.marca = vehiculo_data.marca
        vehiculo.modelo = vehiculo_data.modelo
        vehiculo.patente = vehiculo_data.patente
        vehiculo.anio = vehiculo_data.anio

        db_session.commit()
        db_session.refresh(vehiculo)

        return vehiculo
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar actualizar el vehiculo con ID {vehiculo_id}: {e}",
        )
    
'ACA LA ELIMINACION DEL VEHICULO'
@app.delete("/vehiculos/{vehiculo_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_vehiculo(vehiculo_id: int):
    try:
        vehiculo = Vehiculo.query.get(vehiculo_id)

        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehiculo no encontrado",
            )

        db_session.delete(vehiculo)
        db_session.commit()

        return {"detail": "Vehiculo eliminado correctamente"}
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar eliminar el vehiculo con ID {vehiculo_id}: {e}",
        )

'ACA LA OBTENCION DE TODAS LAS VENTAS'
@app.get("/ventas", response_model=list[RespuestaVenta])
def obtener_ventas():
    try:
        return Venta.query.all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener las ventas: {e}",
        )

'ACA LA OBTENCION DE LAS 5 VENTAS DE MAYOR PRECIO'
@app.get("/ventas/top-5", response_model=list[RespuestaVenta])
def obtener_5_ventas_mayor_precio():
    try:
        return (
            Venta.query
            .order_by(Venta.precio.desc(), Venta.id.asc())
            .limit(5)
            .all()
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener las 5 ventas de mayor precio: {e}",
        )


@app.get("/ventas/{venta_id}", response_model=RespuestaVenta)
def obtener_venta(venta_id: int):
    try:
        venta = Venta.query.get(venta_id)

        if not venta:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada",
            )

        return venta
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener la venta con ID {venta_id}: {e}",
        )


@app.post(
    "/ventas",
    status_code=status.HTTP_201_CREATED,
    response_model=RespuestaVenta,
)
def crear_venta(venta_data: CreacionVenta):
    try:

        vehiculo = Vehiculo.query.get(venta_data.vehiculo_id)
        
        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehiculo no encontrado",
            )

        cliente = Cliente.query.get(venta_data.cliente_id)

        if not cliente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente no encontrado",
            )

        venta = Venta(
            vehiculo_id=venta_data.vehiculo_id,
            fecha=venta_data.fecha, #formato YYYY-MM-DD (2000-01-01)
            hora=venta_data.hora, #formato HH:MM:SS (00:00:00)
            precio=venta_data.precio, #entero
            cliente_id=venta_data.cliente_id
        )

        db_session.add(venta)
        db_session.commit()
        db_session.refresh(venta)

        return venta
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear la venta: {e}",
        )


@app.put("/ventas/{venta_id}", response_model=RespuestaVenta)
def actualizar_venta(venta_id: int, venta_data: CreacionVenta):
    try:
        venta = Venta.query.get(venta_id)

        if not venta:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada",
            )

        vehiculo = Vehiculo.query.get(venta_data.vehiculo_id)

        if not vehiculo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehiculo no encontrado",
            )

        cliente = Cliente.query.get(venta_data.cliente_id)

        if not cliente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente no encontrado",
            )

        venta.vehiculo_id = venta_data.vehiculo_id
        venta.fecha = venta_data.fecha
        venta.hora = venta_data.hora
        venta.precio = venta_data.precio
        venta.cliente_id = venta_data.cliente_id

        db_session.commit()
        db_session.refresh(venta)

        return venta
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar actualizar la venta con ID {venta_id}: {e}",
        )


@app.delete("/ventas/{venta_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_venta(venta_id: int):
    try:
        venta = Venta.query.get(venta_id)

        if not venta:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Venta no encontrada",
            )

        db_session.delete(venta)
        db_session.commit()

        return {"detail": "Venta eliminada correctamente"}
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar eliminar la venta con ID {venta_id}: {e}",
        )
    
'ACA LA LISTA DE CLIENTES'
@app.get("/clientes", response_model=list[RespuestaCliente])
def listar_todos_los_clientes():
    try:
        clientes = Cliente.query.all()
        return clientes
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar listar los clientes: {e}",
        )

'ACA LA LISTA DE CLIENTES CON MAS DE UN VEHICULO'
@app.get("/clientes/multiples-vehiculos", response_model=list[RespuestaCliente])
def listar_clientes_con_mas_de_un_vehiculo():
    try:
        vehiculos_por_cliente = {}
        ventas_cliente_vehiculo = db_session.query(
            Venta.cliente_id,
            Venta.vehiculo_id,
        ).all()

        for cliente_id, vehiculo_id in ventas_cliente_vehiculo:
            vehiculos_por_cliente.setdefault(cliente_id, set()).add(vehiculo_id)

        cliente_ids = [
            cliente_id
            for cliente_id, vehiculos in vehiculos_por_cliente.items()
            if len(vehiculos) > 1
        ]
        return Cliente.query.filter(Cliente.id.in_(cliente_ids)).all()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar listar los clientes que compraron más de un vehiculo: {e}",
        )

'ACA LA OBTENCION DEL CLIENTE POR ID'
@app.get("/clientes/{cliente_id}", response_model=RespuestaCliente)
def obtener_cliente_por_id(cliente_id: int):
    try:
        cliente = Cliente.query.get(cliente_id)

        if not cliente:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente no encontrado",
            )

        return cliente
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar obtener el cliente con ID {cliente_id}: {e}",
        )
    
'ACA LA CREACION DEL CLIENTE'
@app.post("/clientes", status_code=status.HTTP_201_CREATED, response_model=RespuestaCliente)
def crear_nuevo_cliente(cliente_data: CreacionCliente):
    try:
        cliente = Cliente(
            nombre=cliente_data.nombre,
            nacionalidad=cliente_data.nacionalidad,
            email=cliente_data.email
        )

        db_session.add(cliente)
        db_session.commit()
        db_session.refresh(cliente)

        return cliente
    except HTTPException:
        raise
    except Exception as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocurrió un error al intentar crear el cliente: {e}",
        )       