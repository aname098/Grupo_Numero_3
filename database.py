import sqlite3
from pathlib import Path

RUTA_DB = Path(__file__).parent / "datos.db"
RUTA_SCHEMA = Path(__file__).parent / "schema.sql"


def conectar():
    """Abre SQLite y activa las claves foráneas en esta conexión."""
    con = sqlite3.connect(RUTA_DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def consultar(sql, params=()):
    """Ejecuta un SELECT y devuelve una lista de diccionarios."""
    con = conectar()
    try:
        filas = con.execute(sql, params).fetchall()
        return [dict(fila) for fila in filas]
    finally:
        con.close()


def ejecutar(sql, params=()):
    """Ejecuta INSERT, UPDATE o DELETE y devuelve lastrowid."""
    con = conectar()
    try:
        cur = con.execute(sql, params)
        con.commit()
        return cur.lastrowid
    finally:
        con.close()


def ejecutar_muchos(sql, lista_params):
    """Ejecuta un INSERT para una lista de tuplas."""
    con = conectar()
    try:
        con.executemany(sql, lista_params)
        con.commit()
    finally:
        con.close()


def crear_tablas():
    """Crea tablas, vistas y triggers definidos en schema.sql."""
    con = conectar()
    try:
        con.executescript(RUTA_SCHEMA.read_text(encoding="utf-8"))
    finally:
        con.close()
