import os
import subprocess

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy import text


# Carga las variables del archivo .env
load_dotenv()


# Construimos la URL de conexión
DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)


# Creamos el engine de conexión
engine = create_engine(DATABASE_URL)


def limpiar_alembic_version_huerfana():
    """
    Verifica si existe la tabla alembic_version
    y elimina versiones huérfanas si es necesario.
    """

    try:

        with engine.connect() as connection:

            # Verificamos si la tabla existe
            resultado = connection.execute(
                text(
                    """
                    SHOW TABLES LIKE 'alembic_version'
                    """
                )
            )

            tabla_existe = resultado.fetchone()

            if tabla_existe:

                print("⚠️ Tabla alembic_version encontrada")

                versiones = connection.execute(
                    text(
                        """
                        SELECT version_num
                        FROM alembic_version
                        """
                    )
                ).fetchall()

                if versiones:
                    print("🧹 Limpiando versiones huérfanas...")

                    connection.execute(
                        text(
                            """
                            DELETE FROM alembic_version
                            """
                        )
                    )

                    connection.commit()

                    print("✅ Tabla alembic_version limpiada")

    except Exception as error:

        print("❌ Error revisando alembic_version")
        print(error)


def ejecutar_migraciones():
    """
    Genera automáticamente una migración
    y luego aplica upgrade head.
    """

    try:

        print("🚀 Generando migración automática...")

        subprocess.run(
            [
                "alembic",
                "revision",
                "--autogenerate",
                "-m",
                "crear_tabla_libros"
            ],
            check=True
        )

        print("🚀 Aplicando migraciones...")

        subprocess.run(
            [
                "alembic",
                "upgrade",
                "head"
            ],
            check=True
        )

        print("✅ Migraciones aplicadas correctamente")

    except Exception as error:

        print("❌ Error ejecutando migraciones")
        print(error)


if __name__ == "__main__":

    limpiar_alembic_version_huerfana()

    ejecutar_migraciones()