# archivo principal, aqui se crea la app y se juntan todas las rutas
# se levanta con: uvicorn main:app --reload

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.datosIniciales import cargar_datos_iniciales
from routes import authRoutes, citasRoutes, comprasRoutes, productosRoutes, usersRoutes

# la primera vez que se levanta el servidor guarda los datos de ejemplo en mongodb
cargar_datos_iniciales()

# crea la aplicacion, estos datos se ven en la documentacion de /docs
app = FastAPI(
    title="Colección de APIs de la veterinaria Liry",
    description="Ejemplo de FastAPI",
    version="1.0.0"
)


# --- configuracion de cors ---
# lista de direcciones desde donde la ui puede llamar a esta api
# en produccion se leen desde la variable de entorno CORS_ORIGINS separadas por coma
# ejemplo: CORS_ORIGINS=https://mi-front.onrender.com
origins = [
    o.strip().rstrip("/")
    for o in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
    if o.strip()
]


# permite que el navegador deje pasar las llamadas desde los origenes de arriba
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- incluir rutas ---
# cada router trae sus propios endpoints con su prefijo
app.include_router(authRoutes.router)
app.include_router(productosRoutes.router)
app.include_router(usersRoutes.router)
app.include_router(citasRoutes.router)
app.include_router(comprasRoutes.router)
