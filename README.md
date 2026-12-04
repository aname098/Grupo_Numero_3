# API Taller Mecánico Retamal Hermanos

## Descripción

API REST para administrar información del Taller Mecánico Retamal Hermanos. El proyecto utiliza FastAPI y una base de datos SQLite para gestionar vehículos, servicios, órdenes de trabajo, detalles de órdenes y consultas de reportes y bitácora.

## Tecnologías

- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLite

## Estructura del proyecto

```text
Grupo_Numero_3/
├── main.py
├── database.py
├── schemas.py
├── schema.sql
├── seeds.py
├── datos.db
├── requirements.txt
├── README.md
├── .gitignore
└── routers/
    ├── __init__.py
    ├── vehiculos.py
    ├── servicios.py
    ├── ordenes.py
    ├── detalles.py
    └── reportes.py
```

## Módulos y endpoints

### Inicio

| Método | Ruta | Función |
|---|---|---|
| GET | `/` | Mensaje de estado de la API |

### Vehículos

| Método | Ruta | Función |
|---|---|---|
| GET | `/vehiculos` | Listar vehículos |
| GET | `/vehiculos/{patente}` | Consultar un vehículo por patente |
| POST | `/vehiculos` | Crear un vehículo |
| PUT | `/vehiculos/{patente}` | Actualizar un vehículo |
| DELETE | `/vehiculos/{patente}` | Eliminar un vehículo si no tiene órdenes asociadas |

### Servicios

| Método | Ruta | Función |
|---|---|---|
| GET | `/servicios` | Listar servicios |
| GET | `/servicios/{cod_servicio}` | Consultar un servicio por código |
| POST | `/servicios` | Crear un servicio |
| PUT | `/servicios/{cod_servicio}` | Actualizar un servicio |
| DELETE | `/servicios/{cod_servicio}` | Eliminar un servicio si no está relacionado con órdenes o detalles |

### Órdenes de trabajo

| Método | Ruta | Función |
|---|---|---|
| GET | `/ordenes` | Listar órdenes |
| GET | `/ordenes/{id_orden}` | Consultar una orden por identificador |
| POST | `/ordenes` | Crear una orden |
| PUT | `/ordenes/{id_orden}` | Actualizar una orden |
| DELETE | `/ordenes/{id_orden}` | Eliminar una orden si no tiene detalles asociados |

### Detalles de órdenes

| Método | Ruta | Función |
|---|---|---|
| GET | `/detalles` | Listar detalles |
| GET | `/detalles/{id_orden}/{cod_servicio}` | Consultar un detalle |
| POST | `/detalles` | Agregar un detalle a una orden |
| PUT | `/detalles/{id_orden}/{cod_servicio}` | Actualizar el costo de repuestos de un detalle |
| DELETE | `/detalles/{id_orden}/{cod_servicio}` | Eliminar un detalle |

### Reportes y bitácora

| Método | Ruta | Función |
|---|---|---|
| GET | `/reportes/resumen-ordenes` | Consultar el resumen operativo y económico de las órdenes |
| GET | `/reportes/servicios-mas-realizados` | Consultar frecuencia de servicios e ingresos asociados |
| GET | `/bitacora?limite=100` | Consultar eventos registrados en la bitácora; el límite permitido es de 1 a 500 |

## Base de datos

La base de datos SQLite se encuentra en `datos.db`. El esquema de `schema.sql` define las tablas principales `vehiculo`, `servicio`, `orden_trabajo` y `detalle_orden`, además de la tabla `bitacora`, las vistas de consulta y los triggers de validación y auditoría.

`database.py` administra las conexiones SQLite y activa las claves foráneas en cada conexión. `seeds.py` contiene datos iniciales para poblar la base de datos.

> El repositorio incluye una base de datos `datos.db` ya poblada. Para ejecutar el proyecto con esos datos no es necesario volver a sembrarla. No ejecutar `py seeds.py --reiniciar` salvo que se quiera borrar y reconstruir intencionalmente la base de datos; esa opción elimina la base existente.

## Instalación y ejecución en Windows PowerShell

Abrir PowerShell en la carpeta del proyecto y ejecutar:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
uvicorn main:app --reload
```

Si PowerShell bloquea la activación del entorno virtual, se puede ejecutar la política solo para la sesión actual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Con el servidor iniciado, abrir:

- Documentación interactiva Swagger: http://127.0.0.1:8000/docs
- Esquema OpenAPI: http://127.0.0.1:8000/openapi.json

Para detener el servidor, volver a PowerShell y presionar `Ctrl + C`.

## Pruebas de funcionamiento

Se realizaron pruebas de consulta desde Swagger UI. Los ocho endpoints GET documentados en `docs/PRUEBAS_API.md` respondieron con estado HTTP `200 OK` en el entorno local utilizado para la revisión.

Las operaciones POST, PUT y DELETE están implementadas en los routers, pero no se ejecutaron durante esta validación para mantener intactos los registros existentes. Ver el informe de pruebas para el alcance y los resultados.
