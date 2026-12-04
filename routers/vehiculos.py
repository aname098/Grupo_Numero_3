
import sqlite3

from fastapi import APIRouter, HTTPException, Response

import database
from schemas import VehiculoCrear, VehiculoActualizar


router = APIRouter(
    prefix="/vehiculos",
    tags=["Vehículos"]
)


# ============================================================
# FUNCION AUXILIAR
# ============================================================

def normalizar_patente(patente: str):
    return patente.strip().upper()


def buscar_o_404(patente: str):
    patente = normalizar_patente(patente)

    filas = database.consultar(
        "SELECT * FROM vehiculo WHERE patente = ?",
        (patente,)
    )

    if not filas:
        raise HTTPException(
            status_code=404,
            detail="Vehículo no encontrado"
        )

    return filas[0]


# ============================================================
# LISTAR VEHICULOS
# ============================================================

@router.get("")
def listar():
    return database.consultar(
        "SELECT * FROM vehiculo ORDER BY patente"
    )


# ============================================================
# OBTENER VEHICULO
# ============================================================

@router.get("/{patente}")
def obtener(patente: str):
    return buscar_o_404(patente)


# ============================================================
# CREAR VEHICULO
# ============================================================

@router.post("", status_code=201)
def crear(datos: VehiculoCrear):

    patente = normalizar_patente(datos.patente)

    try:
        database.ejecutar(
            """
            INSERT INTO vehiculo
            (patente, marca, modelo)
            VALUES (?, ?, ?)
            """,
            (
                patente,
                datos.marca.strip(),
                datos.modelo.strip()
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(patente)


# ============================================================
# ACTUALIZAR VEHICULO
# ============================================================

@router.put("/{patente}")
def actualizar(patente: str, datos: VehiculoActualizar):

    patente = normalizar_patente(patente)

    buscar_o_404(patente)

    try:
        database.ejecutar(
            """
            UPDATE vehiculo
            SET marca = ?, modelo = ?
            WHERE patente = ?
            """,
            (
                datos.marca.strip(),
                datos.modelo.strip(),
                patente
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(patente)


# ============================================================
# ELIMINAR VEHICULO
# ============================================================

@router.delete("/{patente}", status_code=204)
def borrar(patente: str):

    patente = normalizar_patente(patente)

    buscar_o_404(patente)

    try:
        database.ejecutar(
            "DELETE FROM vehiculo WHERE patente = ?",
            (patente,)
        )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="No se puede borrar el vehículo porque tiene órdenes asociadas"
        )

    return Response(status_code=204)
