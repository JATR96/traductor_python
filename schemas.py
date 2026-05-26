from typing import Optional

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field


# =========================================================
# Esquema base compartido
# =========================================================
# Contiene los campos comunes utilizados
# tanto para creación como actualización.
class LibroBase(BaseModel):

    # Título obligatorio y no vacío
    titulo: str = Field(
        ...,
        min_length=1,
        description="Título del libro"
    )

    # Autor obligatorio y no vacío
    autor: str = Field(
        ...,
        min_length=1,
        description="Autor del libro"
    )

    # Rating entre 1 y 5
    rating: int = Field(
        ...,
        ge=1,
        le=5,
        description="Calificación entre 1 y 5"
    )


# =========================================================
# Esquema para creación
# =========================================================
# Hereda todas las validaciones del esquema base.
class LibroCreate(LibroBase):
    pass


# =========================================================
# Esquema para actualización
# =========================================================
# Los campos son opcionales porque el usuario
# podría actualizar solo algunos valores.
class LibroUpdate(BaseModel):

    titulo: Optional[str] = Field(
        None,
        min_length=1,
        description="Nuevo título del libro"
    )

    autor: Optional[str] = Field(
        None,
        min_length=1,
        description="Nuevo autor del libro"
    )

    rating: Optional[int] = Field(
        None,
        ge=1,
        le=5,
        description="Nueva calificación entre 1 y 5"
    )


# =========================================================
# Esquema de respuesta
# =========================================================
# Incluye el id generado por la base de datos.
class LibroRead(LibroBase):

    id: int

    # Permite convertir automáticamente
    # modelos SQLAlchemy -> respuestas Pydantic
    model_config = ConfigDict(
        from_attributes=True
    )