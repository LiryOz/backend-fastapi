# API FastAPI con Autenticación JWT

Este repositorio contiene una aplicación backend desarrollada con **FastAPI**, que implementa autenticación mediante **JSON Web Tokens (JWT)** y gestión de configuración con **Pydantic Settings**.

---

## Estructura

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
└── utils/
    └── jwtUtils.py    -> crea los tokens

## Cómo funciona una petición

UI  ->  route  ->  service  ->  repository
         ^ valida con el model     ^ devuelve los datos

1.Route (citasRoutes.py): recibe el POST /api/v1/citas. FastAPI revisa el body con CitaRequest, y si falta un dato o la fecha viene mal responde 422 sin ejecutar tu código.

2.Service (citasService.py): convierte la fecha a texto y le pone id y creadaEn.

3.Repository (citasRepository.py): guarda la cita en la colección "citas" de MongoDB.

4.La respuesta sale con la forma de CitaResponse.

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
3. En **Network Access**, agregar la IP `0.0.0.0/0` (permitir desde cualquier lugar). Es necesario porque Render cambia de IP.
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

### En Render

En el servicio del backend, ir a **Environment** y agregar la variable `MONGODB_URI` con la misma dirección del `.env`. Luego hacer **Manual Deploy**.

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

* **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🛑 Salir del Entorno Virtual

Una vez que hayas finalizado tu trabajo, puedes desactivar el entorno virtual ejecutando:

```bash
deactivate
```