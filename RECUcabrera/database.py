from sqlalchemy import create_engine, Column, Integer, String, Date, Time, ForeignKey
from sqlalchemy.orm import scoped_session, sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base


engine = create_engine("sqlite:///database.db")
db_session = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()
Base.query = db_session.query_property()


class Medico(Base):
    __tablename__ = "medico"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    direccion = Column(String(100), nullable=False)
    telefono = Column(String(100), nullable=False)
    ciudad = Column(String(100), nullable=False)

    turnos = relationship("Turno", back_populates="medico")

class Paciente(Base):
    __tablename__ = "paciente"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    nacionalidad = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)

    turnos = relationship("Turno", back_populates="paciente")

class Turno(Base):
    __tablename__ = "turno"

    id = Column(Integer, primary_key=True)
    fecha = Column(Date, nullable=False)
    hora = Column(Time, nullable=False)
    medico_id = Column(Integer, ForeignKey("medico.id"), nullable=False)
    paciente_id = Column(Integer, ForeignKey("paciente.id"), nullable=False)

    medico = relationship("Medico", back_populates="turnos")
    paciente = relationship("Paciente", back_populates="turnos")


Base.metadata.create_all(engine, Base.metadata.tables.values(), checkfirst=True)