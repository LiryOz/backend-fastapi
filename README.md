# 🐈 Veterinaria Liry - Backend (API FastAPI)

API REST de la Veterinaria Liry hecha con **FastAPI**. Maneja productos, citas, usuarios y pagos con **Webpay Plus**. Protege las rutas con **JSON Web Tokens (JWT)** y roles, y guarda los datos en **MongoDB Atlas**.

| | Enlace |
|---|---|
| API publicada (Render) | https://liry-backend.onrender.com |
| Documentación Swagger | https://liry-backend.onrender.com/docs |
| Documentación ReDoc | https://liry-backend.onrender.com/redoc |
| Repositorio del frontend | https://github.com/LiryOz/Eva3-FullStack |

> ⏳ El plan gratuito de Render apaga el servicio tras 15 minutos sin uso. La primera petición después de eso puede tardar cerca de un minuto.

---

## Tecnologías

| Herramienta | Uso |
|---|---|
| **FastAPI** | Rutas REST y documentación automática (Swagger) |
| **Pydantic / Pydantic Settings** | Validación de los datos que llegan y lectura del `.env` |
| **PyJWT** | Crear y validar los tokens |
| **PyMongo** | Conexión con MongoDB Atlas |
| **mongomock** | Base simulada en memoria cuando no hay `MONGODB_URI` |
| **transbank-sdk** | Pagos con Webpay Plus (ambiente de integración) |
| **Uvicorn** | Servidor que ejecuta la API |

---

## Estructura

```
backend-fastapi/
├── main.py            -> arranca la app, configura cors y junta las rutas
├── config/
│   ├── settings.py    -> lee el .env (SECRET_KEY, algoritmo, minutos del token, MONGODB_URI)
│   ├── database.py    -> se conecta a mongodb y entrega las colecciones
│   └── datosIniciales.py -> datos de ejemplo que se guardan si la base esta vacia
├── routes/            -> los endpoints (las urls que llama la ui)
├── services/          -> la logica (validar, armar datos, crear ids)
├── repositories/      -> leen y guardan en las colecciones de mongodb
├── models/            -> la forma de los datos que entran y salen
├── middlewares/
│   └── validacion_token.py -> revisa el token en rutas protegidas
├── utils/
│   └── jwtUtils.py    -> crea los tokens
├── postman/           -> coleccion de Postman para probar la API
├── render.yaml        -> configuracion para publicar en Render
└── .env.example       -> variables de entorno que hay que completar
```

## Cómo funciona una petición

```
UI  ->  route  ->  service  ->  repository  ->  MongoDB
         ^ valida con el model     ^ devuelve los datos
```

1.Route (citasRoutes.py): recibe el POST /api/v1/citas. FastAPI revisa el body con CitaRequest, y si falta un dato o la fecha viene mal responde 422 sin ejecutar tu código.

2.Service (citasService.py): convierte la fecha a texto y le pone id y creadaEn.

3.Repository (citasRepository.py): guarda la cita en la colección "citas" de MongoDB.

4.La respuesta sale con la forma de CitaResponse.

---

## Endpoints

Todas las rutas usan JSON. Salvo el inicio de sesión, todas piden el token en la cabecera `Authorization: Bearer <token>`.

| Método | Ruta | Quién puede | Qué hace |
|---|---|---|---|
| POST | `/api/v1/auth/iniciar-sesion` | Público | Recibe correo y contraseña, devuelve el usuario y su token |
| POST | `/api/v1/auth/renovar-token` | Token válido | Entrega un token nuevo antes de que venza el actual |
| GET | `/api/v1/productos` | Token válido | Lista los productos |
| POST | `/api/v1/productos` | Vendedor o admin | Crea un producto |
| PUT | `/api/v1/productos/{id}` | Vendedor o admin | Edita un producto |
| DELETE | `/api/v1/productos/{id}` | Vendedor o admin | Elimina un producto |
| GET | `/api/v1/usuarios` | Admin | Lista los usuarios (sin contraseñas) |
| POST | `/api/v1/usuarios` | Admin | Crea un usuario |
| PUT | `/api/v1/usuarios/{id}` | Admin | Edita un usuario (contraseña vacía = se mantiene) |
| DELETE | `/api/v1/usuarios/{id}` | Admin | Elimina un usuario (no la propia cuenta) |
| GET | `/api/v1/citas` | Admin | Lista las citas |
| POST | `/api/v1/citas` | Token válido | Agenda una cita |
| DELETE | `/api/v1/citas/{id}` | Admin | Elimina una cita |
| POST | `/api/v1/compras/generar-link-pago` | Token válido | Calcula el total y pide a Webpay el link de pago |
| POST | `/api/v1/compras/confirmar-pago` | Token válido | Confirma el pago con Webpay |

Códigos de respuesta: **200** correcto, **201** creado, **204** eliminado, **400** la operación no se puede hacer, **401** sin token o token inválido, **403** el rol no tiene permiso, **404** no existe, **422** datos inválidos.

### Probar la API en Swagger

1. Abrir `/docs` (en local o en Render).
2. En `POST /api/v1/auth/iniciar-sesion` presionar **Try it out**, escribir un usuario de prueba y presionar **Execute**.
3. Copiar el `token` de la respuesta.
4. Presionar **Authorize** (candado arriba a la derecha), pegar el token y confirmar.

También se puede probar con la colección de Postman de la carpeta `postman/`.

## Requisitos Previos

Antes de comenzar, asegúrate de tener instalado en tu sistema:
* **Python 3.10** a **Python 3.14**
* **Pip** (administrador de paquetes de Python).

---

## Configuración del Entorno de Desarrollo

Sigue estos pasos secuenciales para preparar y ejecutar la aplicación en tu máquina local.

### 1. Crear el Entorno Virtual

Abre una terminal en la raíz del proyecto y ejecuta el siguiente comando para crear la carpeta del entorno virtual (`venv`):

```bash
python -m venv venv
```

---

### 2. Activar el Entorno Virtual

Ejecuta el comando correspondiente a tu sistema operativo y shell:

* **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```

* **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  *(Si aparece un error sobre políticas de ejecución en PowerShell, ejecuta primero: `Set-ExecutionPolicy -ExecutionPolicy Process -Scope Process`)*

* **Windows (CMD):**
  ```cmd
  venv\Scripts\activate.bat
  ```

> 💡 **Verificación:** Sabrás que el entorno está activo porque verás el prefijo `(venv)` en tu terminal.

---

### 3. Instalar Dependencias

Con el entorno virtual activado, instala todas las librerías necesarias mediante el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

### 4. Configurar Variables de Entorno

Crea un archivo llamado `.env` en la raíz del proyecto y agrega las variables requeridas por la aplicación (que también están en el archivo .env.example):

```env
# Clave secreta para firmar tokens (Genera una segura en producción)
SECRET_KEY="tu_clave_secreta_super_segura_aqui"

# Algoritmo de encriptación JWT
ALGORITHM="HS256"

# Tiempo de expiración del token (en minutos)
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Dirección de MongoDB Atlas (ver la sección "Base de datos MongoDB")
# Si se deja vacía se usa una base de prueba en memoria que se borra al apagar el servidor
MONGODB_URI="mongodb+srv://usuario:clave@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority"

# Nombre de la base de datos (opcional)
MONGODB_DB="veterinaria_liry"
```

---

## Base de datos MongoDB

Los usuarios, productos y citas se guardan en **MongoDB Atlas** (plan gratuito M0). Así los datos no se pierden cuando Render reinicia el servidor.

### Crear la base en MongoDB Atlas

1. Crear una cuenta en [https://www.mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas) y crear un cluster **M0 (Free)**.
2. En **Database Access**, crear un usuario de base de datos con su contraseña (por ejemplo `liry_app`). Esta contraseña no debe llevar caracteres como `@`, `:` o `/`, porque rompen la dirección.
3. En **Network Access → IP Access List**, agregar la IP del equipo de desarrollo y los rangos de salida de Render (ver la sección "Publicar en Render"). Otra opción es `0.0.0.0/0` (permitir desde cualquier lugar); la base igual queda protegida por usuario y contraseña.
4. En el cluster, presionar **Connect → Drivers → Python** y copiar la dirección `mongodb+srv://...`, reemplazando `<db_password>` por la contraseña del paso 2.
5. Pegar esa dirección en `MONGODB_URI` del archivo `.env`.

### Datos iniciales

La primera vez que se levanta el servidor, `config/datosIniciales.py` guarda los datos de ejemplo en las colecciones `usuarios`, `productos` y `citas`. Solo lo hace si la colección está vacía, así que los cambios hechos desde la UI no se borran al reiniciar. Para volver a los datos de ejemplo, se borra la colección en Atlas (**Browse Collections**) y se reinicia el servidor.

### Usuarios de prueba

| Rol | Correo | Contraseña | Estado |
|---|---|---|---|
| Admin | admin@liry.cl | H0clFnDwxx31Q35VhXbq | Activo |
| Vendedor | vendedor1@liry.cl | mxXKNfKpHLHf6He5T1EF | Activo |
| Vendedor | vendedor2@liry.cl | WuFW9PXtLtrZvY78tfwJ | Inactivo (no puede entrar) |
| Admin | admin2@liry.cl | hMwNuMUn0BqPWZ3tHUpl | Activo |
| Vendedor | vendedor3@liry.cl | Vendedor3-Liry | Activo |
| Admin | admin3@liry.cl | Admin3-Liry | Activo |
| Vendedor | vendedor4@liry.cl | Vendedor4-Liry | Activo |

> Son datos de prueba de un proyecto de estudiantes. La cuenta `ui@liry.cl` es la cuenta técnica del frontend: no aparece en el listado y no se puede editar ni eliminar.

---

## Publicar en Render

El servicio se crea con el archivo `render.yaml` (blueprint). En el panel del servicio, en **Environment**, deben estar estas variables:

| Variable | Valor |
|---|---|
| `SECRET_KEY` | La genera Render automáticamente |
| `ALGORITHM` | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30` |
| `CORS_ORIGINS` | URL del frontend en Render (sin `/` al final) |
| `MONGODB_URI` | La misma dirección de MongoDB Atlas del `.env` |
| `MONGODB_DB` | `veterinaria_liry` |

Después de cambiar variables o de hacer push, usar **Manual Deploy → Deploy latest commit**.

### Permitir a Render conectarse a MongoDB Atlas

Atlas rechaza las conexiones de IP que no están en su lista. Si en los **Logs** de Render aparece `ServerSelectionTimeoutError` o `SSL handshake failed`, falta este paso:

1. En Render, presionar **Connect → Outbound** y copiar los rangos de IP que aparecen (por ejemplo `74.220.48.0/24` y `74.220.56.0/24`).
2. En Atlas, ir a **Network Access → IP Access List → Add IP Address**, pegar cada rango y confirmar.
3. Cuando aparezcan como **Active**, reiniciar el servicio en Render.

---

## Ejecutar la Aplicación

Para iniciar el servidor de desarrollo local con recarga en tiempo real (*hot-reload*):

```bash
python -m uvicorn main:app --reload
```

La API comenzará a responder en: `http://127.0.0.1:8000`

---

## Documentación Interactiva

FastAPI genera documentación interactiva de forma automática. Puedes acceder a ella desde tu navegador mientras la aplicación se esté ejecutando:

* **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) (en Render: [https://liry-backend.onrender.com/docs](https://liry-backend.onrender.com/docs))
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) (en Render: [https://liry-backend.onrender.com/redoc](https://liry-backend.onrender.com/redoc))

---

## 🛑 Salir del Entorno Virtual

Una vez que hayas finalizado tu trabajo, puedes desactivar el entorno virtual ejecutando:

```bash
deactivate
```