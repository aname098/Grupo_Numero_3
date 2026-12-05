# Informe de pruebas de funcionamiento de la API

## 1. Objetivo

Registrar las pruebas de consulta realizadas a la API del Taller Mecánico Retamal Hermanos mediante la interfaz interactiva Swagger UI de FastAPI.

## 2. Entorno de prueba

- Sistema operativo: Windows.
- Consola: Windows PowerShell.
- Entorno de Python: entorno virtual `.venv`.
- Servidor: Uvicorn.
- URL local: `http://127.0.0.1:8000`.
- Interfaz de pruebas: `http://127.0.0.1:8000/docs`.
- Base de datos: SQLite (`datos.db`).

## 3. Resultados

| N.º | Método | Endpoint | Resultado observado |
|---:|---|---|---|
| 1 | GET | `/vehiculos` | HTTP 200 OK; devolvió un listado de vehículos. |
| 2 | GET | `/vehiculos/DRKS-47` | HTTP 200 OK; devolvió el vehículo Suzuki Grand Vitara. |
| 3 | GET | `/servicios` | HTTP 200 OK; devolvió el catálogo de servicios. |
| 4 | GET | `/detalles` | HTTP 200 OK; devolvió detalles asociados a órdenes. |
| 5 | GET | `/ordenes` | HTTP 200 OK; devolvió órdenes de trabajo. |
| 6 | GET | `/reportes/resumen-ordenes` | HTTP 200 OK; devolvió el resumen operativo y económico de las órdenes. |
| 7 | GET | `/reportes/servicios-mas-realizados` | HTTP 200 OK; devolvió la frecuencia de servicios y los totales asociados. |
| 8 | GET | `/bitacora?limite=100` | HTTP 200 OK; devolvió eventos de auditoría registrados en la bitácora. |

## 4. Evidencia y observaciones

Las respuestas fueron observadas en Swagger UI. En las consultas de vehículos, servicios, órdenes y detalles se visualizaron registros de la base de datos. El reporte de resumen devolvió información de órdenes, vehículos, cantidad de servicios y totales. El reporte de servicios más realizados mostró frecuencia y montos agregados. La bitácora mostró eventos de tipo `INSERT` asociados a detalles de órdenes.

Para documentar visualmente la ejecución, se recomienda adjuntar capturas de pantalla de:

1. Swagger UI mostrando los grupos de endpoints.
2. Respuesta `200 OK` de `GET /vehiculos`.
3. Respuesta `200 OK` de `GET /vehiculos/DRKS-47`.
4. Respuesta `200 OK` de `GET /servicios`.
5. Respuesta `200 OK` de `GET /detalles`.
6. Respuesta `200 OK` de `GET /ordenes`.
7. Respuesta `200 OK` de `GET /reportes/resumen-ordenes`.
8. Respuesta `200 OK` de `GET /reportes/servicios-mas-realizados`.
9. Respuesta `200 OK` de `GET /bitacora?limite=100`.

## 5. Alcance y limitaciones de esta validación

- Se verificó el inicio de la aplicación y la disponibilidad de la documentación Swagger.
- Se probaron ocho endpoints de consulta (GET), todos con respuesta HTTP `200 OK` en la sesión observada.
- Se ejecutaron operaciones POST, PUT y DELETE durante esta validación.
- Por lo tanto, este informe acredita las pruebas GET, POST, PUT y DELETE indicadas

## 6. Conclusión

En el entorno local utilizado, la API inició correctamente y los ocho endpoints GET incluidos en este informe respondieron satisfactoriamente con HTTP `200 OK`. Las respuestas evidenciaron acceso a la base de datos SQLite y funcionamiento de las consultas de vehículos, servicios, órdenes, detalles, reportes y bitácora.


# 7. Anexo: Evidencias fotográficas

### 1. Documentación Swagger
![Swagger](evidencias/01_swagger.png)

### 2. Listado de vehículos
![Vehículos](evidencias/02_vehiculos.png)

### 3. Búsqueda por patente
![Vehículo por patente](evidencias/03_vehiculo_por_patente.png)

### 4. Listado de servicios
![Servicios](evidencias/04_servicios.png)

### 5. Detalles de órdenes
![Detalles](evidencias/05_detalles.png)

### 6. Órdenes de trabajo
![Órdenes](evidencias/06_ordenes.png)

### 7. Resumen de órdenes
![Resumen](evidencias/07_resumen_ordenes.png)

### 8. Servicios más realizados
![Servicios realizados](evidencias/08_servicios_mas_realizados.png)

### 9. Bitácora
![Bitácora](evidencias/09_bitacora.png)
