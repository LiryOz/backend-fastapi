# lista en memoria con los productos de la tienda
# la imagen es la ruta del archivo dentro de la ui
# se reinicia cada vez que se levanta el servidor
productos = [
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
]

# devuelve todos los productos
def obtener_productos():
    return productos


# busca un producto por su id, devuelve None si no existe
def buscar_producto_por_id(id: int):
    for producto in productos:
        if producto["id"] == id:
            return producto
    return None


# busca el id mas alto y le suma uno
# si la lista esta vacia parte desde 1
def siguiente_id():
    id_mayor = 0
    for producto in productos:
        if producto["id"] > id_mayor:
            id_mayor = producto["id"]
    return id_mayor + 1


# agrega un producto nuevo al final de la lista
def guardar_producto(producto):
    productos.append(producto)
    return producto


# saca un producto de la lista
def borrar_producto(producto):
    productos.remove(producto)
