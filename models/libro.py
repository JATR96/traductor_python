from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


# Modelo ORM que representa la tabla "libros" en MySQL.
class Libro(Base):

    # Nombre de la tabla en la base de datos.
    __tablename__ = "libros"


    # Llave primaria autoincremental.
    # SQLAlchemy generará automáticamente el valor.
    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )


    # Título del libro.
    # nullable=False indica que el campo es obligatorio.
    titulo = Column(
        String(255),
        nullable=False
    )


    # Autor del libro.
    # También es obligatorio.
    autor = Column(
        String(255),
        nullable=False
    )


    # Rating del libro.
    # Más adelante validaremos que solo permita valores entre 1 y 5.
    rating = Column(
        Integer,
        nullable=False
    )