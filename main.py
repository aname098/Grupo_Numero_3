from fastapi import FastAPI
from routers import vehiculos, servicios, ordenes, detalles, reportes

app = FastAPI(
    title="API Taller Mecánico Retamal Hermanos",
    description="API de órdenes de trabajo construida sobre la base de datos normalizada del Trabajo 3.",
    version="1.0.0",
)


@app.get("/", tags=["Inicio"])
def inicio():
    return {"mensaje": "API del Taller Mecánico Retamal Hermanos funcionando"}


app.include_router(vehiculos.router)
app.include_router(servicios.router)
app.include_router(ordenes.router)
app.include_router(detalles.router)
app.include_router(reportes.router)
