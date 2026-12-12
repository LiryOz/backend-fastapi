# datos de ejemplo que se guardan en mongodb la primera vez que se levanta el servidor
# solo se cargan si la coleccion esta vacia, asi no se borran los cambios hechos desde la ui
# si se quiere volver a estos datos hay que vaciar la coleccion en mongodb atlas

from config.database import coleccion_citas, coleccion_productos, coleccion_usuarios

usuarios_iniciales = [
    {
        "id": 1,
        "nombre": "Admin Principal",
        "apellido": "",
        "email": "admin@liry.cl",
        "password": "H0clFnDwxx31Q35VhXbq",
        "rol": "admin",
        "estado": "Activo",
    },
    {
        "id": 2,
        "nombre": "Elva Lazo",
        "apellido": "",
        "email": "vendedor1@liry.cl",
        "password": "mxXKNfKpHLHf6He5T1EF",
        "rol": "vendedor",
        "estado": "Activo",
    },
    {
        "id": 3,
        "nombre": "Liry La Brijida",
        "apellido": "Pozo Palma",
        "email": "vendedor2@liry.cl",
        "password": "WuFW9PXtLtrZvY78tfwJ",
        "rol": "vendedor",
        "estado": "Inactivo",
    },
    {
        "id": 4,
        "nombre": "Aquiles Bailo",
        "apellido": "",
        "email": "admin2@liry.cl",
        "password": "hMwNuMUn0BqPWZ3tHUpl",
        "rol": "admin",
        "estado": "Activo",
    },
    {
        "id": 5,
        "nombre": "UI-veterinaria",
        "apellido": "",
        "email": "ui@liry.cl",
        "password": "ui-local-dev-2026-dejen-mimir",
        "rol": "ui",
        "estado": "Activo",
        # marca que es una cuenta de servicio y no se muestra en el listado
        "es_servicio": True,
    },
    {
        "id": 6,
        "nombre": "Marta",
        "apellido": "Pérez",
        "email": "vendedor3@liry.cl",
        "password": "Vendedor3-Liry",
        "rol": "vendedor",
        "estado": "Activo",
    },
    {
        "id": 7,
        "nombre": "Jorge",
        "apellido": "Soto",
        "email": "admin3@liry.cl",
        "password": "Admin3-Liry",
        "rol": "admin",
        "estado": "Activo",
    },
    {
        "id": 8,
        "nombre": "Camila",
        "apellido": "Reyes",
        "email": "vendedor4@liry.cl",
        "password": "Vendedor4-Liry",
        "rol": "vendedor",
        "estado": "Activo",
    },
]

# la imagen es la ruta del archivo dentro de la ui (carpeta public)
productos_iniciales = [
    {
        "id": 1,
        "nombre": "Corona Plateada Con Perlas Blancas Para Gatos",
        "descripcion": "Corona decorativa con perlas blancas para gatos.",
        "precio": 7990,
        "imagen": "/imagenProducto1.png",
    },
    {
        "id": 2,
        "nombre": "Mascara de Batman Talla XS Para Gatos Hasta 6 Meses",
        "descripcion": "Disfraz talla XS, ideal para gatos de hasta 6 meses.",
        "precio": 5190,
        "imagen": "/imagenProducto2.png",
    },
    {
        "id": 3,
        "nombre": "Leonardo Lata para Gato",
        "descripcion": "Alimento húmedo para consentir a tu gato.",
        "precio": 4900,
        "imagen": "/imagenProducto3.png",
    },
    {
        "id": 4,
        "nombre": "Cama BRNX con Forma de Hoja - Talla M para Perros y Gatos",
        "descripcion": "Cama con forma de hoja, talla M para perros y gatos.",
        "precio": 15000,
        "imagen": "/imagenProducto4.png",
    },
    {
        "id": 5,
        "nombre": "Churu Atun - Pote con 50 Unidades de Snack Cremoso para Gatos",
        "descripcion": "Snack cremoso de atún con 50 unidades para gatos.",
        "precio": 9500,
        "imagen": "/imagenProducto5.png",
    },
    # los productos nuevos usan el logo porque todavia no tienen foto
    {
        "id": 6,
        "nombre": "Rascador de Cartón con Hierba Gatera",
        "descripcion": "Rascador de cartón resistente que incluye hierba gatera.",
        "precio": 6990,
        "imagen": "/Logo.png",
    },
    {
        "id": 7,
        "nombre": "Collar Reflectante Talla S para Perros",
        "descripcion": "Collar ajustable con cinta reflectante para paseos de noche.",
        "precio": 3490,
        "imagen": "/Logo.png",
    },
    {
        "id": 8,
        "nombre": "Shampoo Hipoalergénico para Mascotas 250 ml",
        "descripcion": "Shampoo suave para pieles sensibles de perros y gatos.",
        "precio": 5990,
        "imagen": "/Logo.png",
    },
]

citas_iniciales = [
    {
        "id": 1,
        "nombreDueño": "Paola Pozo",
        "nombrePaciente": "Liry la Brijida",
        "especiePaciente": "Gato",
        "fechaCita": "2026-10-20",
        "motivo": "Control general",
        "creadaEn": "2026-10-18T10:00:00.000Z",
    },
    {
        "id": 2,
        "nombreDueño": "Aquiles Bailo",
        "nombrePaciente": "Chocolo",
        "especiePaciente": "Perro",
        "fechaCita": "2026-10-21",
        "motivo": "Vacunacion",
        "creadaEn": "2026-10-18T11:30:00.000Z",
    },
    {
        "id": 3,
        "nombreDueño": "Sofia Rojas",
        "nombrePaciente": "Stalin",
        "especiePaciente": "Gato",
        "fechaCita": "2026-10-22",
        "motivo": "Revision",
        "creadaEn": "2026-10-18T12:15:00.000Z",
    },
    {
        "id": 4,
        "nombreDueño": "Deborah Palma",
        "nombrePaciente": "Toby",
        "especiePaciente": "Perro",
        "fechaCita": "2026-12-15",
        "motivo": "Desparasitacion",
        "creadaEn": "2026-12-10T09:20:00.000Z",
    },
    {
        "id": 5,
        "nombreDueño": "Ignacio Fuentes",
        "nombrePaciente": "Kiwi",
        "especiePaciente": "Otro",
        "fechaCita": "2026-12-17",
        "motivo": "Revision de plumas",
        "creadaEn": "2026-12-10T15:45:00.000Z",
    },
    {
        "id": 6,
        "nombreDueño": "Valentina Muñoz",
        "nombrePaciente": "Mishi",
        "especiePaciente": "Gato",
        "fechaCita": "2026-12-19",
        "motivo": "Esterilizacion",
        "creadaEn": "2026-12-11T18:05:00.000Z",
    },
]


# guarda una lista en la coleccion solo si la coleccion no tiene nada
def cargar_si_esta_vacia(coleccion, datos):
    if coleccion.count_documents({}) == 0:
        # se mandan copias porque insert_many le agrega "_id" a cada diccionario
        copias = []
        for dato in datos:
            copias.append(dict(dato))
        coleccion.insert_many(copias)


# se llama una vez desde main.py al levantar el servidor
def cargar_datos_iniciales():
    cargar_si_esta_vacia(coleccion_usuarios, usuarios_iniciales)
    cargar_si_esta_vacia(coleccion_productos, productos_iniciales)
    cargar_si_esta_vacia(coleccion_citas, citas_iniciales)
