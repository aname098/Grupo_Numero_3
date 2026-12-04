
import sys
import database


# ============================================================
# DATOS INICIALES DEL TALLER MECÁNICO RETAMAL HERMANOS
# ============================================================

VEHICULOS = [
    ('DRKS-47', 'Suzuki', 'Grand Vitara'),
    ('FBPS-05', 'Mitsubishi', 'L200'),
    ('FWYR-38', 'Toyota', 'Hilux'),
    ('GFZK-29', 'Kia', 'Morning'),
    ('GKTF-33', 'Kia', 'Rio'),
    ('HGBR-12', 'Chevrolet', 'Spark GT'),
    ('HSVK-40', 'Chery', 'Tiggo'),
    ('HXPL-17', 'Chevrolet', 'Sail'),
    ('JLXB-96', 'Mazda', '3'),
    ('JRGW-85', 'Suzuki', 'Swift'),
    ('JYDF-64', 'Volkswagen', 'Gol'),
    ('KDJT-42', 'Toyota', 'Yaris'),
    ('KSWB-26', 'Toyota', 'Corolla'),
    ('KTVC-54', 'Peugeot', '208'),
    ('LBTS-63', 'Hyundai', 'Accent'),
    ('LPZW-80', 'Hyundai', 'Tucson'),
    ('LTRX-79', 'Renault', 'Duster'),
    ('PHTL-91', 'Ford', 'Ranger'),
    ('PSDH-71', 'Nissan', 'Versa'),
    ('RCJH-58', 'Nissan', 'Navara')
]


SERVICIOS = [
    ('S01', 'Cambio de aceite y filtro', 15000),
    ('S02', 'Cambio de pastillas de freno', 25000),
    ('S03', 'Alineación y balanceo', 22000),
    ('S04', 'Diagnóstico con escáner', 18000),
    ('S05', 'Cambio de correa de distribución', 90000),
    ('S06', 'Cambio de amortiguadores', 45000),
    ('S07', 'Carga de aire acondicionado', 35000),
    ('S08', 'Cambio de batería', 8000),
    ('S09', 'Afinamiento de motor', 40000),
    ('S10', 'Cambio de embrague', 120000),
    ('S11', 'Limpieza de inyectores', 30000)
]


ORDENES = [
    (1381, '2026-08-06', 'KDJT-42', None),
    (1382, '2026-08-06', 'KSWB-26', 'S07'),
    (1383, '2026-08-08', 'HXPL-17', 'S11'),
    (1384, '2026-08-11', 'HGBR-12', 'S03'),
    (1385, '2026-08-17', 'GFZK-29', 'S03'),
    (1386, '2026-08-18', 'HXPL-17', None),
    (1387, '2026-08-19', 'HSVK-40', None),
    (1388, '2026-08-19', 'PSDH-71', 'S11'),
    (1389, '2026-08-22', 'FWYR-38', None),
    (1390, '2026-08-25', 'LBTS-63', 'S10'),
    (1391, '2026-08-26', 'RCJH-58', None),
    (1392, '2026-09-04', 'GFZK-29', None),
    (1393, '2026-09-08', 'PSDH-71', None),
    (1394, '2026-09-09', 'JLXB-96', None),
    (1395, '2026-09-11', 'LBTS-63', None),
    (1396, '2026-09-12', 'JYDF-64', None),
    (1397, '2026-09-17', 'LPZW-80', 'S03'),
    (1398, '2026-09-22', 'PHTL-91', None),
    (1399, '2026-10-01', 'JRGW-85', 'S11'),
    (1400, '2026-10-06', 'KDJT-42', None),
    (1401, '2026-10-09', 'FBPS-05', None),
    (1402, '2026-10-12', 'KDJT-42', None),
    (1403, '2026-10-15', 'HXPL-17', None),
    (1404, '2026-10-17', 'DRKS-47', 'S07'),
    (1405, '2026-10-20', 'JRGW-85', None),
    (1406, '2026-10-22', 'LTRX-79', None),
    (1407, '2026-10-23', 'FWYR-38', 'S03'),
    (1408, '2026-10-24', 'GKTF-33', 'S06'),
    (1409, '2026-10-29', 'HSVK-40', None),
    (1410, '2026-10-30', 'KTVC-54', None)
]


DETALLES = [
    (1381, 'S01', 42200, 15000),
    (1381, 'S02', 57600, 25000),
    (1381, 'S05', 116900, 90000),
    (1381, 'S09', 50900, 40000),
    (1381, 'S10', 222800, 120000),

    (1382, 'S06', 174500, 45000),

    (1383, 'S01', 48800, 15000),
    (1383, 'S03', None, 22000),
    (1383, 'S08', 68100, 8000),

    (1384, 'S01', 50900, 15000),
    (1384, 'S02', 32400, 25000),
    (1384, 'S04', None, 18000),
    (1384, 'S09', 42600, 40000),
    (1384, 'S11', 12900, 30000),

    (1385, 'S01', 50900, 15000),
    (1385, 'S02', 36500, 25000),
    (1385, 'S05', 93900, 90000),
    (1385, 'S11', 21100, 30000),

    (1386, 'S03', None, 22000),
    (1386, 'S11', 20000, 30000),

    (1387, 'S01', 39900, 15000),
    (1387, 'S02', None, 25000),
    (1387, 'S07', 15600, 35000),
    (1387, 'S08', 100600, 8000),

    (1388, 'S02', 47600, 25000),
    (1388, 'S06', 189700, 45000),
    (1388, 'S09', 49700, 40000),

    (1389, 'S01', 46600, 15000),
    (1389, 'S02', 50300, 25000),
    (1389, 'S04', None, 18000),
    (1389, 'S09', 52800, 40000),
    (1389, 'S11', 21500, 30000),

    (1390, 'S01', 44400, 15000),
    (1390, 'S07', 22500, 35000),
    (1390, 'S09', 38500, 40000),

    (1391, 'S01', 35700, 15000),
    (1391, 'S04', None, 18000),
    (1391, 'S11', 14300, 30000),

    (1392, 'S01', 50300, 15000),
    (1392, 'S02', 32000, 25000),
    (1392, 'S03', None, 22000),
    (1392, 'S08', 72700, 8000),
    (1392, 'S09', 59300, 40000),

    (1393, 'S07', 21500, 35000),
    (1393, 'S11', 14000, 30000),

    (1394, 'S01', 38000, 15000),
    (1394, 'S02', 51600, 25000),
    (1394, 'S07', 17800, 35000),
    (1394, 'S09', 48400, 40000),

    (1395, 'S01', None, 15000),
    (1395, 'S02', 30900, 25000),
    (1395, 'S03', None, 22000),
    (1395, 'S05', 117700, 90000),
    (1395, 'S09', 31300, 40000),

    (1396, 'S01', 49100, 15000),
    (1396, 'S02', 56600, 25000),
    (1396, 'S03', None, 22000),
    (1396, 'S08', 79400, 8000),

    (1397, 'S01', 32600, 15000),
    (1397, 'S02', 48600, 25000),
    (1397, 'S04', None, 18000),
    (1397, 'S08', 76000, 8000),

    (1398, 'S01', 51200, 15000),
    (1398, 'S02', 54000, 25000),
    (1398, 'S07', 21900, 35000),
    (1398, 'S08', 100200, 8000),
    (1398, 'S09', 42400, 40000),

    (1399, 'S03', None, 22000),

    (1400, 'S01', 35100, 15000),
    (1400, 'S05', 91900, 90000),
    (1400, 'S09', 59000, 40000),
    (1400, 'S11', 12300, 30000),

    (1401, 'S06', 184000, 45000),
    (1401, 'S09', 59200, 40000),

    (1402, 'S03', None, 22000),
    (1402, 'S04', None, 18000),

    (1403, 'S06', 142500, 45000),
    (1403, 'S09', 54700, 40000),

    (1404, 'S01', 47500, 15000),
    (1404, 'S02', 54000, 25000),
    (1404, 'S04', None, 18000),
    (1404, 'S08', 74000, 8000),

    (1405, 'S06', 167600, 45000),
    (1405, 'S11', 23800, 30000),

    (1406, 'S01', 45100, 15000),
    (1406, 'S02', 42400, 25000),
    (1406, 'S06', 136500, 45000),
    (1406, 'S10', 241800, 120000),
    (1406, 'S11', 15900, 30000),

    (1407, 'S07', 15200, 35000),

    (1408, 'S01', 48900, 15000),
    (1408, 'S05', 145300, 90000),
    (1408, 'S08', 70300, 8000),
    (1408, 'S09', 34800, 40000),

    (1409, 'S01', 41900, 15000),
    (1409, 'S06', 170400, 45000),
    (1409, 'S08', 94000, 8000),

    (1410, 'S01', 51500, 15000),
    (1410, 'S07', 23100, 35000),
    (1410, 'S11', 24500, 30000)
]


# ============================================================
# FUNCIÓN PARA CREAR Y CARGAR LA BASE DE DATOS
# ============================================================

def sembrar(reiniciar=False):

    # Evitar borrar una base de datos existente accidentalmente.
    if database.RUTA_DB.exists():

        if not reiniciar:
            print("La base de datos ya existe.")
            print("No se modificaron ni eliminaron datos.")
            print("Para reiniciarla, ejecuta: python seeds.py --reiniciar")
            return

        database.RUTA_DB.unlink()
        print("Base de datos anterior eliminada.")

    # Crear tablas, vistas y triggers.
    database.crear_tablas()

    # Primero se insertan las tablas principales.
    database.ejecutar_muchos(
        """
        INSERT INTO vehiculo
        (patente, marca, modelo)
        VALUES (?, ?, ?)
        """,
        VEHICULOS
    )

    database.ejecutar_muchos(
        """
        INSERT INTO servicio
        (cod_servicio, servicio, valor_mano_obra)
        VALUES (?, ?, ?)
        """,
        SERVICIOS
    )

    # Después se insertan las órdenes.
    database.ejecutar_muchos(
        """
        INSERT INTO orden_trabajo
        (id_orden, fecha_ingreso, patente, cod_pendiente)
        VALUES (?, ?, ?, ?)
        """,
        ORDENES
    )

    # Finalmente se insertan los detalles.
    database.ejecutar_muchos(
        """
        INSERT INTO detalle_orden
        (id_orden, cod_servicio, costo_repuestos, valor_mano_obra)
        VALUES (?, ?, ?, ?)
        """,
        DETALLES
    )

    print("\nBase de datos creada y sembrada correctamente.")
    print("\nRESUMEN DE REGISTROS:")

    for tabla in [
        "vehiculo",
        "servicio",
        "orden_trabajo",
        "detalle_orden",
        "bitacora"
    ]:

        filas = database.consultar(
            f"SELECT COUNT(*) AS cantidad FROM {tabla}"
        )

        print(f"{tabla}: {filas[0]['cantidad']} filas")


# ============================================================
# EJECUCIÓN PRINCIPAL
# ============================================================

if __name__ == "__main__":

    reiniciar = "--reiniciar" in sys.argv

    sembrar(reiniciar)
