import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base


# Carga las variables del archivo .env
load_dotenv()


# Obtenemos las variables de entorno
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")


# Construimos la URL de conexión para MySQL usando PyMySQL
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


# Creamos el engine principal de SQLAlchemy.
# El engine es el encargado de conectarse a la base de datos.
engine = create_engine(
    DATABASE_URL,
    echo=True
)


# SessionLocal será la fábrica de sesiones.
# Cada petición de FastAPI usará una sesión independiente.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base será la clase base para todos nuestros modelos ORM.
Base = declarative_base()


# Dependencia para FastAPI.
# Abre una sesión de base de datos por request
# y garantiza su cierre aunque ocurra un error.
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Prueba rápida de conexión.
# Permite verificar si la conexión a MySQL funciona correctamente.
if __name__ == "__main__":

    try:
        with engine.connect():
            print("✅ Conexión exitosa a MySQL")

    except Exception as error:
        print("❌ Error de conexión")
        print(error)