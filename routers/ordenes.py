
import sqlite3

from fastapi import APIRouter, HTTPException, Response

import database
from schemas import OrdenCrear, OrdenActualizar


router = APIRouter(
    prefix="/ordenes",
    tags=["Órdenes de trabajo"]
)


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def normalizar_patente(patente: str):
    return patente.strip().upper()


def normalizar_codigo(codigo):
    if codigo is None:
        return None

    return codigo.strip().upper()


def buscar_o_404(id_orden: int):

    filas = database.consultar(
        "SELECT * FROM orden_trabajo WHERE id_orden = ?",
        (id_orden,)
    )

    if not filas:
        raise HTTPException(
            status_code=404,
            detail="Orden de trabajo no encontrada"
        )

    return filas[0]


# ============================================================
# LISTAR ORDENES
# ============================================================

@router.get("")
def listar():

    return database.consultar(
        "SELECT * FROM orden_trabajo ORDER BY id_orden"
    )


# ============================================================
# OBTENER ORDEN
# ============================================================

@router.get("/{id_orden}")
def obtener(id_orden: int):

    return buscar_o_404(id_orden)


# ============================================================
# CREAR ORDEN
# ============================================================

@router.post("", status_code=201)
def crear(datos: OrdenCrear):

    patente = normalizar_patente(datos.patente)
    cod_pendiente = normalizar_codigo(datos.cod_pendiente)

    try:
        nuevo_id = database.ejecutar(
            """
            INSERT INTO orden_trabajo
            (fecha_ingreso, patente, cod_pendiente)
            VALUES (?, ?, ?)
            """,
            (
                datos.fecha_ingreso,
                patente,
                cod_pendiente
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(nuevo_id)


# ============================================================
# ACTUALIZAR ORDEN
# ============================================================

@router.put("/{id_orden}")
def actualizar(id_orden: int, datos: OrdenActualizar):

    buscar_o_404(id_orden)

    patente = normalizar_patente(datos.patente)
    cod_pendiente = normalizar_codigo(datos.cod_pendiente)

    try:
        database.ejecutar(
            """
            UPDATE orden_trabajo
            SET fecha_ingreso = ?,
                patente = ?,
                cod_pendiente = ?
            WHERE id_orden = ?
            """,
            (
                datos.fecha_ingreso,
                patente,
                cod_pendiente,
                id_orden
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(id_orden)


# ============================================================
# ELIMINAR ORDEN
# ============================================================

@router.delete("/{id_orden}", status_code=204)
def borrar(id_orden: int):

    buscar_o_404(id_orden)

    try:
        database.ejecutar(
            "DELETE FROM orden_trabajo WHERE id_orden = ?",
            (id_orden,)
        )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="No se puede borrar la orden porque tiene detalles asociados"
        )

    return Response(status_code=204)
