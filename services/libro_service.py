from sqlalchemy.orm import Session

from models.libro import Libro

from schemas import LibroCreate
from schemas import LibroUpdate

# =========================================================
# Servicio para listar todos los libros
# =========================================================
# Esta función consulta la tabla "libros"
# y devuelve todos los registros existentes.

def listar_libros(db: Session):

    # Realiza una consulta SELECT * FROM libros
    libros = db.query(Libro).all()

    return libros

# =========================================================
# Servicio para crear un nuevo libro
# =========================================================

def crear_libro(
    db: Session,
    datos: LibroCreate
):

    # Convertimos los datos del esquema Pydantic
    # en una instancia del modelo ORM Libro.
    nuevo_libro = Libro(
        titulo=datos.titulo,
        autor=datos.autor,
        rating=datos.rating
    )

    # Agregamos el nuevo libro a la sesión.
    db.add(nuevo_libro)

    # Confirmamos los cambios en la base de datos.
    db.commit()

    # Refrescamos el objeto para obtener
    # valores generados por la BD como el id.
    db.refresh(nuevo_libro)

    # Retornamos el libro ya persistido.
    return nuevo_libro

# =========================================================
# Servicio para obtener un libro por ID
# =========================================================

def obtener_libro_por_id(
    db: Session,
    id: int
):

    # Buscamos el libro cuyo id coincida
    # con el valor recibido.
    libro = (
        db.query(Libro)
        .filter(Libro.id == id)
        .first()
    )

    # Retornamos el libro encontrado
    # o None si no existe.
    return libro

# =========================================================
# Servicio para actualizar un libro
# =========================================================

def actualizar_libro(
    db: Session,
    id: int,
    datos: LibroUpdate
):

    # Buscamos el libro existente.
    libro = obtener_libro_por_id(
        db=db,
        id=id
    )

    # Si el libro no existe,
    # retornamos None.
    if libro is None:
        return None

    # Obtenemos únicamente los campos enviados
    # en la petición.
    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    # Recorremos los campos enviados
    # y actualizamos el objeto.
    for campo, valor in datos_actualizados.items():
        setattr(libro, campo, valor)

    # Confirmamos los cambios.
    db.commit()

    # Refrescamos el objeto actualizado.
    db.refresh(libro)

    # Retornamos el libro actualizado.
    return libro

# =========================================================
# Servicio para eliminar un libro
# =========================================================

def eliminar_libro(
    db: Session,
    id: int
):

    # Buscamos el libro existente.
    libro = obtener_libro_por_id(
        db=db,
        id=id
    )

    # Si el libro no existe,
    # retornamos None.
    if libro is None:
        return None

    # Marcamos el objeto para eliminación.
    db.delete(libro)

    # Confirmamos los cambios en MySQL.
    db.commit()

    # Retornamos el libro eliminado.
    return libro