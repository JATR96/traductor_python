from fastapi import FastAPI

from api.libros import router as libros_router

from fastapi.middleware.cors import CORSMiddleware

# Creamos la instancia principal de FastAPI.
# Esta variable "app" será el punto central de nuestra API.
app = FastAPI(
    title="API Biblioteca Personal",
    description="Una API para gestionar tu biblioteca personal de libros.",
    version="1.0.0",
)

# =========================================================
# Configuración de CORS
# =========================================================
# Lista de orígenes permitidos.
origins = [

    # Frontend Angular
    "http://localhost:4200",

    # Frontend React + Vite
    "http://localhost:5173"
]


# =========================================================
# Middleware CORS
# =========================================================
# Permite que aplicaciones frontend
# puedan consumir esta API.
app.add_middleware(
    CORSMiddleware,

    allow_origins=origins,

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)

# Endpoint de prueba
# Este endpoint sirve para verificar que la API está funcionando correctamente.
@app.get("/")
def home():
    """
    Endpoint básico de prueba.
    
    Retorna un mensaje JSON indicando que la API está activa.
    """
    
    return {
        "mensaje": "API Biblioteca Personal funcionando correctamente 📚"
    }

# =========================================================
# Registro del router de libros
# =========================================================
app.include_router(libros_router)