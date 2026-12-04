
from typing import Optional
from datetime import datetime

from pydantic import BaseModel, Field, field_validator


# ============================================================
# VEHICULOS
# ============================================================

class VehiculoCrear(BaseModel):
    patente: str = Field(min_length=1, max_length=12)
    marca: str = Field(min_length=1, max_length=50)
    modelo: str = Field(min_length=1, max_length=50)


class VehiculoActualizar(BaseModel):
    marca: str = Field(min_length=1, max_length=50)
    modelo: str = Field(min_length=1, max_length=50)


# ============================================================
# SERVICIOS
# ============================================================

class ServicioCrear(BaseModel):
    cod_servicio: str = Field(
        min_length=2,
        max_length=10,
        pattern=r"^S"
    )

    servicio: str = Field(
        min_length=1,
        max_length=100
    )

    valor_mano_obra: int = Field(ge=0)


class ServicioActualizar(BaseModel):
    servicio: str = Field(
        min_length=1,
        max_length=100
    )

    valor_mano_obra: int = Field(ge=0)


# ============================================================
# VALIDACION DE FECHAS
# ============================================================

def validar_fecha(fecha: str) -> str:
    """Comprueba que la fecha exista y tenga formato AAAA-MM-DD."""
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        raise ValueError("La fecha debe ser válida y tener formato AAAA-MM-DD")

    return fecha


# ============================================================
# ORDENES DE TRABAJO
# ============================================================

class OrdenCrear(BaseModel):
    fecha_ingreso: str = Field(
        pattern=r"^\d{4}-\d{2}-\d{2}$"
    )

    patente: str = Field(
        min_length=1,
        max_length=12
    )

    cod_pendiente: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=10,
        pattern=r"^S"
    )

    @field_validator("fecha_ingreso")
    @classmethod
    def validar_fecha_ingreso(cls, valor):
        return validar_fecha(valor)


class OrdenActualizar(BaseModel):
    fecha_ingreso: str = Field(
        pattern=r"^\d{4}-\d{2}-\d{2}$"
    )

    patente: str = Field(
        min_length=1,
        max_length=12
    )

    cod_pendiente: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=10,
        pattern=r"^S"
    )

    @field_validator("fecha_ingreso")
    @classmethod
    def validar_fecha_ingreso(cls, valor):
        return validar_fecha(valor)


# ============================================================
# DETALLES DE ORDEN
# ============================================================

class DetalleCrear(BaseModel):
    id_orden: int

    cod_servicio: str = Field(
        min_length=2,
        max_length=10,
        pattern=r"^S"
    )

    costo_repuestos: Optional[int] = Field(
        default=None,
        ge=0
    )


class DetalleActualizar(BaseModel):
    costo_repuestos: Optional[int] = Field(
        default=None,
        ge=0
    )
