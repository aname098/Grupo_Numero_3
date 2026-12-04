
import sqlite3

from fastapi import APIRouter, HTTPException, Response

import database
from schemas import ServicioCrear, ServicioActualizar


router = APIRouter(
    prefix="/servicios",
    tags=["Servicios"]
)


# ============================================================
# FUNCION AUXILIAR
# ============================================================

def normalizar_codigo(cod_servicio: str):
    return cod_servicio.strip().upper()


def buscar_o_404(cod_servicio: str):
    codigo = normalizar_codigo(cod_servicio)

    filas = database.consultar(
        "SELECT * FROM servicio WHERE cod_servicio = ?",
        (codigo,)
    )

    if not filas:
        raise HTTPException(
            status_code=404,
            detail="Servicio no encontrado"
        )

    return filas[0]


# ============================================================
# LISTAR SERVICIOS
# ============================================================

@router.get("")
def listar():
    return database.consultar(
        "SELECT * FROM servicio ORDER BY cod_servicio"
    )


# ============================================================
# OBTENER SERVICIO
# ============================================================

@router.get("/{cod_servicio}")
def obtener(cod_servicio: str):
    return buscar_o_404(cod_servicio)


# ============================================================
# CREAR SERVICIO
# ============================================================

@router.post("", status_code=201)
def crear(datos: ServicioCrear):

    codigo = normalizar_codigo(datos.cod_servicio)

    try:
        database.ejecutar(
            """
            INSERT INTO servicio
            (cod_servicio, servicio, valor_mano_obra)
            VALUES (?, ?, ?)
            """,
            (
                codigo,
                datos.servicio.strip(),
                datos.valor_mano_obra
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(codigo)


# ============================================================
# ACTUALIZAR SERVICIO
# ============================================================

@router.put("/{cod_servicio}")
def actualizar(cod_servicio: str, datos: ServicioActualizar):

    codigo = normalizar_codigo(cod_servicio)

    buscar_o_404(codigo)

    try:
        database.ejecutar(
            """
            UPDATE servicio
            SET servicio = ?, valor_mano_obra = ?
            WHERE cod_servicio = ?
            """,
            (
                datos.servicio.strip(),
                datos.valor_mano_obra,
                codigo
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(codigo)


# ============================================================
# ELIMINAR SERVICIO
# ============================================================

@router.delete("/{cod_servicio}", status_code=204)
def borrar(cod_servicio: str):

    codigo = normalizar_codigo(cod_servicio)

    buscar_o_404(codigo)

    try:
        database.ejecutar(
            "DELETE FROM servicio WHERE cod_servicio = ?",
            (codigo,)
        )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="No se puede borrar el servicio porque está asociado a órdenes o detalles"
        )

    return Response(status_code=204)
