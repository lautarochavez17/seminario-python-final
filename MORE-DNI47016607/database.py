from sqlalchemy import create_engine, Column, Integer, String, Date, Time, ForeignKey
from sqlalchemy.orm import scoped_session, sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base


engine = create_engine("sqlite:///database.db")
db_session = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()
Base.query = db_session.query_property()


class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id = Column(Integer, primary_key=True)
    marca = Column(String(100), nullable=False)
    modelo = Column(String(100), nullable=False)
    patente = Column(String(100), nullable=False)
    anio = Column(Integer, nullable=False)

    ventas = relationship("Venta", back_populates="vehiculo")


class Venta(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True)
    fecha = Column(Date, nullable=False)
    hora = Column(Time, nullable=False)
    precio = Column(Integer, nullable=False)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"), nullable=False)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)

    vehiculo = relationship("Vehiculo", back_populates="ventas")
    cliente = relationship("Cliente")

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    nacionalidad = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)

Base.metadata.create_all(engine, Base.metadata.tables.values(), checkfirst=True)