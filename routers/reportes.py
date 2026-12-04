
from fastapi import APIRouter, Query

import database


router = APIRouter(
    tags=["Reportes y bitácora"]
)


# ============================================================
# REPORTE 1: RESUMEN DE ORDENES
# ============================================================

@router.get("/reportes/resumen-ordenes")
def resumen_ordenes():
    """
    Reporte 1:
    Muestra el resumen económico y operativo de cada orden.
    """

    return database.consultar(
        """
        SELECT *
        FROM v_resumen_orden
        ORDER BY fecha DESC, orden DESC
        """
    )


# ============================================================
# REPORTE 2: SERVICIOS MAS REALIZADOS
# ============================================================

@router.get("/reportes/servicios-mas-realizados")
def servicios_mas_realizados():
    """
    Reporte 2:
    Muestra la cantidad de veces que se realizó cada servicio
    y los ingresos generados por mano de obra y repuestos.
    """

    return database.consultar(
        """
        SELECT
            s.cod_servicio,
            s.servicio,

            COUNT(d.cod_servicio) AS veces_realizado,

            COALESCE(
                SUM(d.valor_mano_obra), 0
            ) AS total_mano_obra,

            COALESCE(
                SUM(d.costo_repuestos), 0
            ) AS total_repuestos,

            COALESCE(
                SUM(
                    d.valor_mano_obra +
                    COALESCE(d.costo_repuestos, 0)
                ), 0
            ) AS total_generado

        FROM servicio s

        INNER JOIN detalle_orden d
            ON d.cod_servicio = s.cod_servicio

        GROUP BY
            s.cod_servicio,
            s.servicio

        ORDER BY
            veces_realizado DESC,
            s.cod_servicio ASC
        """
    )


# ============================================================
# CONSULTA DE BITACORA
# ============================================================

@router.get("/bitacora")
def bitacora(
    limite: int = Query(
        default=100,
        ge=1,
        le=500
    )
):
    """
    Consulta de solo lectura de los eventos
    registrados automáticamente por los triggers.
    """

    return database.consultar(
        """
        SELECT *
        FROM bitacora
        ORDER BY id_bitacora DESC
        LIMIT ?
        """,
        (limite,)
    )
