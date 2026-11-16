# archivo principal, aqui se crea la app y se juntan todas las rutas
# se levanta con: uvicorn main:app --reload

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import authRoutes, citasRoutes, productosRoutes, usersRoutes

# crea la aplicacion, estos datos se ven en la documentacion de /docs
app = FastAPI(
    title="Mi ejemplo de API",
    description="Ejemplo de FastAPI",
    version="1.0.0"
)


# --- configuracion de cors ---
# lista de direcciones desde donde la ui puede llamar a esta api
# si la ui corre en otro puerto hay que agregarlo aqui
origins = [
    "http://localhost:3000",
    "https://miapp.com"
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
