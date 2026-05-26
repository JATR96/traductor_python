from typing import List

from fastapi import APIRouter
from fastapi import Depends

from fastapi import HTTPException
from fastapi import Path
from fastapi import status

from sqlalchemy.orm import Session

from database import get_db

from schemas import LibroCreate
from schemas import LibroUpdate
from schemas import LibroRead

from services.libro_service import listar_libros
from services.libro_service import crear_libro
from services.libro_service import obtener_libro_por_id
from services.libro_service import actualizar_libro
from services.libro_service import eliminar_libro

# =========================================================
# Router principal para libros
# =========================================================
router = APIRouter(
    prefix="/api/libros",
    tags=["Libros"]
)


# =========================================================
# Endpoint: GET /api/libros
# =========================================================
# Devuelve la lista completa de libros.
@router.get(
    "",
    response_model=List[LibroRead]
)
def obtener_libros(
    db: Session = Depends(get_db)
):

    # Llamamos al servicio encargado
    # de consultar los libros en la BD.
    return listar_libros(db)

# =========================================================
# Endpoint: POST /api/libros
# =========================================================
# Permite crear un nuevo libro.
@router.post(
    "",
    response_model=LibroRead,
    status_code=status.HTTP_201_CREATED
)
def registrar_libro(
    datos: LibroCreate,
    db: Session = Depends(get_db)
):

    # Llamamos al servicio encargado
    # de guardar el libro en la BD.
    return crear_libro(
        db=db,
        datos=datos
    )

# =========================================================
# Endpoint: GET /api/libros/{id}
# =========================================================
# Permite obtener un libro específico
# usando su identificador.
@router.get(
    "/{id}",
    response_model=LibroRead
)
def obtener_libro(
    id: int = Path(
        ...,
        gt=0,
        description="ID del libro"
    ),
    db: Session = Depends(get_db)
):

    # Buscamos el libro en la BD.
    libro = obtener_libro_por_id(
        db=db,
        id=id
    )

    # Si el libro no existe,
    # devolvemos un error HTTP 404.
    if libro is None:

        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    # Retornamos el libro encontrado.
    return libro

# =========================================================
# Endpoint: PUT /api/libros/{id}
# =========================================================
# Permite actualizar un libro existente.
@router.put(
    "/{id}",
    response_model=LibroRead
)
def editar_libro(
    id: int = Path(
        ...,
        gt=0,
        description="ID del libro"
    ),
    datos: LibroUpdate = ...,
    db: Session = Depends(get_db)
):

    # Ejecutamos la actualización.
    libro_actualizado = actualizar_libro(
        db=db,
        id=id,
        datos=datos
    )

    # Si el libro no existe,
    # retornamos error 404.
    if libro_actualizado is None:

        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    # Retornamos el libro actualizado.
    return libro_actualizado

# =========================================================
# Endpoint: DELETE /api/libros/{id}
# =========================================================
# Permite eliminar un libro existente.
@router.delete(
    "/{id}",
    status_code=status.HTTP_200_OK
)
def borrar_libro(
    id: int = Path(
        ...,
        gt=0,
        description="ID del libro"
    ),
    db: Session = Depends(get_db)
):

    # Ejecutamos la eliminación.
    libro_eliminado = eliminar_libro(
        db=db,
        id=id
    )

    # Si el libro no existe,
    # retornamos error 404.
    if libro_eliminado is None:

        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    # Retornamos un mensaje simple
    # indicando éxito.
    return {
        "mensaje": "Libro eliminado correctamente"
    }