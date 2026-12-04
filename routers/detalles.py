
import sqlite3

from fastapi import APIRouter, HTTPException, Response

import database
from schemas import DetalleCrear, DetalleActualizar


router = APIRouter(
    prefix="/detalles",
    tags=["Detalles de órdenes"]
)


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def normalizar_codigo(cod_servicio: str):
    return cod_servicio.strip().upper()


def buscar_o_404(id_orden: int, cod_servicio: str):

    codigo = normalizar_codigo(cod_servicio)

    filas = database.consultar(
        """
        SELECT *
        FROM detalle_orden
        WHERE id_orden = ? AND cod_servicio = ?
        """,
        (id_orden, codigo)
    )

    if not filas:
        raise HTTPException(
            status_code=404,
            detail="Detalle de orden no encontrado"
        )

    return filas[0]


# ============================================================
# LISTAR DETALLES
# ============================================================

@router.get("")
def listar():

    return database.consultar(
        """
        SELECT *
        FROM detalle_orden
        ORDER BY id_orden, cod_servicio
        """
    )


# ============================================================
# OBTENER DETALLE
# ============================================================

@router.get("/{id_orden}/{cod_servicio}")
def obtener(id_orden: int, cod_servicio: str):

    return buscar_o_404(id_orden, cod_servicio)


# ============================================================
# CREAR DETALLE
# ============================================================

@router.post("", status_code=201)
def crear(datos: DetalleCrear):

    codigo = normalizar_codigo(datos.cod_servicio)

    # Obtener el valor de mano de obra vigente del servicio.

    servicio = database.consultar(
        """
        SELECT valor_mano_obra
        FROM servicio
        WHERE cod_servicio = ?
        """,
        (codigo,)
    )

    if not servicio:
        raise HTTPException(
            status_code=400,
            detail="El servicio indicado no existe"
        )

    # Conservar el valor histórico de mano de obra.

    valor_mano_obra = servicio[0]["valor_mano_obra"]

    try:
        database.ejecutar(
            """
            INSERT INTO detalle_orden
            (
                id_orden,
                cod_servicio,
                costo_repuestos,
                valor_mano_obra
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                datos.id_orden,
                codigo,
                datos.costo_repuestos,
                valor_mano_obra
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(datos.id_orden, codigo)


# ============================================================
# ACTUALIZAR DETALLE
# ============================================================

@router.put("/{id_orden}/{cod_servicio}")
def actualizar(
    id_orden: int,
    cod_servicio: str,
    datos: DetalleActualizar
):

    codigo = normalizar_codigo(cod_servicio)

    buscar_o_404(id_orden, codigo)

    try:
        database.ejecutar(
            """
            UPDATE detalle_orden
            SET costo_repuestos = ?
            WHERE id_orden = ? AND cod_servicio = ?
            """,
            (
                datos.costo_repuestos,
                id_orden,
                codigo
            )
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return buscar_o_404(id_orden, codigo)


# ============================================================
# ELIMINAR DETALLE
# ============================================================

@router.delete("/{id_orden}/{cod_servicio}", status_code=204)
def borrar(id_orden: int, cod_servicio: str):

    codigo = normalizar_codigo(cod_servicio)

    buscar_o_404(id_orden, codigo)

    try:
        database.ejecutar(
            """
            DELETE FROM detalle_orden
            WHERE id_orden = ? AND cod_servicio = ?
            """,
            (id_orden, codigo)
        )

    except sqlite3.IntegrityError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return Response(status_code=204)
