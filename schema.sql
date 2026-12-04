
PRAGMA foreign_keys = ON;

-- ============================================================
-- TALLER MECÁNICO RETAMAL HERMANOS
-- MODELO NORMALIZADO DEL TRABAJO 3
-- Cuatro tablas principales
-- ============================================================


-- ============================================================
-- 1. TABLA VEHICULO
-- ============================================================

CREATE TABLE IF NOT EXISTS vehiculo (
    patente TEXT PRIMARY KEY
        CHECK (LENGTH(TRIM(patente)) > 0),

    marca TEXT NOT NULL
        CHECK (LENGTH(TRIM(marca)) > 0),

    modelo TEXT NOT NULL
        CHECK (LENGTH(TRIM(modelo)) > 0)
);


-- ============================================================
-- 2. TABLA SERVICIO
-- ============================================================

CREATE TABLE IF NOT EXISTS servicio (
    cod_servicio TEXT PRIMARY KEY
        CHECK (cod_servicio LIKE 'S%'),

    servicio TEXT NOT NULL
        CHECK (LENGTH(TRIM(servicio)) > 0),

    valor_mano_obra INTEGER NOT NULL
        CHECK (valor_mano_obra >= 0)
);


-- ============================================================
-- 3. TABLA ORDEN_TRABAJO
-- ============================================================

CREATE TABLE IF NOT EXISTS orden_trabajo (
    id_orden INTEGER PRIMARY KEY,

    fecha_ingreso TEXT NOT NULL
        CHECK (LENGTH(TRIM(fecha_ingreso)) > 0),

    patente TEXT NOT NULL,

    cod_pendiente TEXT,

    FOREIGN KEY (patente)
        REFERENCES vehiculo(patente),

    FOREIGN KEY (cod_pendiente)
        REFERENCES servicio(cod_servicio)
);


-- ============================================================
-- 4. TABLA DETALLE_ORDEN
-- ============================================================

CREATE TABLE IF NOT EXISTS detalle_orden (
    id_orden INTEGER NOT NULL,

    cod_servicio TEXT NOT NULL,

    costo_repuestos INTEGER
        CHECK (costo_repuestos >= 0),

    valor_mano_obra INTEGER NOT NULL
        CHECK (valor_mano_obra >= 0),

    PRIMARY KEY (id_orden, cod_servicio),

    FOREIGN KEY (id_orden)
        REFERENCES orden_trabajo(id_orden),

    FOREIGN KEY (cod_servicio)
        REFERENCES servicio(cod_servicio)
);


-- ============================================================
-- 5. TABLA BITACORA
-- ============================================================

CREATE TABLE IF NOT EXISTS bitacora (
    id_bitacora INTEGER PRIMARY KEY AUTOINCREMENT,

    tabla TEXT NOT NULL,

    accion TEXT NOT NULL,

    descripcion TEXT NOT NULL,

    fecha TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- ============================================================
-- 6. VISTA RESUMEN DE ORDENES
-- ============================================================

DROP VIEW IF EXISTS v_resumen_orden;

CREATE VIEW v_resumen_orden AS

SELECT
    o.id_orden AS orden,
    o.fecha_ingreso AS fecha,
    o.patente,

    v.marca || ' ' || v.modelo AS vehiculo,

    o.cod_pendiente,

    COUNT(d.cod_servicio) AS cantidad_servicios,

    SUM(
        CASE
            WHEN d.cod_servicio IS NOT NULL
                 AND d.costo_repuestos IS NULL
            THEN 1
            ELSE 0
        END
    ) AS servicios_sin_repuestos,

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
    ) AS total_orden

FROM orden_trabajo o

JOIN vehiculo v
    ON v.patente = o.patente

LEFT JOIN detalle_orden d
    ON d.id_orden = o.id_orden

GROUP BY
    o.id_orden,
    o.fecha_ingreso,
    o.patente,
    v.marca,
    v.modelo,
    o.cod_pendiente;


-- ============================================================
-- 7. VISTA TRABAJO REALIZADO
-- ============================================================

DROP VIEW IF EXISTS v_trabajo;

CREATE VIEW v_trabajo AS

SELECT
    o.id_orden AS orden,
    o.fecha_ingreso AS fecha,

    strftime('%Y-%m', o.fecha_ingreso) AS mes,

    v.patente,
    v.marca,
    v.modelo,

    s.servicio,

    d.valor_mano_obra AS mano_obra,

    COALESCE(d.costo_repuestos, 0) AS repuestos,

    d.valor_mano_obra +
        COALESCE(d.costo_repuestos, 0) AS total_linea

FROM orden_trabajo o

JOIN vehiculo v
    ON v.patente = o.patente

JOIN detalle_orden d
    ON d.id_orden = o.id_orden

JOIN servicio s
    ON s.cod_servicio = d.cod_servicio;


-- ============================================================
-- 8. TRIGGERS DE VALIDACION
-- ============================================================

-- Impide realizar el mismo servicio que está pendiente
-- en la orden.

CREATE TRIGGER IF NOT EXISTS trg_detalle_no_es_pendiente

BEFORE INSERT ON detalle_orden

WHEN NEW.cod_servicio = (
    SELECT cod_pendiente
    FROM orden_trabajo
    WHERE id_orden = NEW.id_orden
)

BEGIN

    SELECT RAISE(
        ABORT,
        'El servicio pendiente no puede estar realizado en la misma orden'
    );

END;


-- Impide actualizar un detalle con el servicio pendiente.

CREATE TRIGGER IF NOT EXISTS trg_detalle_no_es_pendiente_update

BEFORE UPDATE OF id_orden, cod_servicio ON detalle_orden

WHEN NEW.cod_servicio = (
    SELECT cod_pendiente
    FROM orden_trabajo
    WHERE id_orden = NEW.id_orden
)

BEGIN

    SELECT RAISE(
        ABORT,
        'El servicio pendiente no puede estar realizado en la misma orden'
    );

END;


-- Impide marcar como pendiente un servicio que ya está realizado.

CREATE TRIGGER IF NOT EXISTS trg_orden_pendiente_no_realizado

BEFORE UPDATE OF cod_pendiente ON orden_trabajo

WHEN NEW.cod_pendiente IS NOT NULL

AND EXISTS (
    SELECT 1
    FROM detalle_orden d
    WHERE d.id_orden = NEW.id_orden
      AND d.cod_servicio = NEW.cod_pendiente
)

BEGIN

    SELECT RAISE(
        ABORT,
        'El servicio pendiente ya está realizado en esta orden'
    );

END;


-- ============================================================
-- 9. TRIGGERS DE AUDITORIA: DETALLE_ORDEN
-- ============================================================

-- Registrar inserciones.

CREATE TRIGGER IF NOT EXISTS trg_auditar_detalle_insert

AFTER INSERT ON detalle_orden

BEGIN

    INSERT INTO bitacora (
        tabla,
        accion,
        descripcion
    )

    VALUES (
        'detalle_orden',
        'INSERT',
        'Servicio ' || NEW.cod_servicio ||
        ' agregado a la orden ' || NEW.id_orden
    );

END;


-- Registrar actualizaciones.

CREATE TRIGGER IF NOT EXISTS trg_auditar_detalle_update

AFTER UPDATE ON detalle_orden

BEGIN

    INSERT INTO bitacora (
        tabla,
        accion,
        descripcion
    )

    VALUES (
        'detalle_orden',
        'UPDATE',
        'Detalle de la orden ' || NEW.id_orden ||
        ', servicio ' || NEW.cod_servicio ||
        ' actualizado'
    );

END;


-- Registrar eliminaciones.

CREATE TRIGGER IF NOT EXISTS trg_auditar_detalle_delete

AFTER DELETE ON detalle_orden

BEGIN

    INSERT INTO bitacora (
        tabla,
        accion,
        descripcion
    )

    VALUES (
        'detalle_orden',
        'DELETE',
        'Servicio ' || OLD.cod_servicio ||
        ' eliminado de la orden ' || OLD.id_orden
    );

END;


-- ============================================================
-- 10. TRIGGER DE AUDITORIA: VEHICULO
-- ============================================================

CREATE TRIGGER IF NOT EXISTS trg_auditar_vehiculo

AFTER UPDATE OF marca, modelo ON vehiculo

WHEN OLD.marca <> NEW.marca
  OR OLD.modelo <> NEW.modelo

BEGIN

    INSERT INTO bitacora (
        tabla,
        accion,
        descripcion
    )

    VALUES (
        'vehiculo',
        'UPDATE',
        'Datos del vehículo ' || NEW.patente ||
        ' actualizados'
    );

END;


-- ============================================================
-- 11. TRIGGER DE AUDITORIA: SERVICIO
-- ============================================================

CREATE TRIGGER IF NOT EXISTS trg_auditar_precio_servicio

AFTER UPDATE OF valor_mano_obra ON servicio

WHEN OLD.valor_mano_obra <> NEW.valor_mano_obra

BEGIN

    INSERT INTO bitacora (
        tabla,
        accion,
        descripcion
    )

    VALUES (
        'servicio',
        'UPDATE',
        'Precio del servicio ' || NEW.cod_servicio ||
        ' cambió de ' || OLD.valor_mano_obra ||
        ' a ' || NEW.valor_mano_obra
    );

END;


-- ============================================================
-- 12. TRIGGER DE AUDITORIA: ORDEN_TRABAJO
-- ============================================================

CREATE TRIGGER IF NOT EXISTS trg_auditar_orden

AFTER UPDATE OF fecha_ingreso, patente, cod_pendiente
ON orden_trabajo

WHEN OLD.fecha_ingreso <> NEW.fecha_ingreso

  OR OLD.patente <> NEW.patente

  OR COALESCE(OLD.cod_pendiente, '')
     <> COALESCE(NEW.cod_pendiente, '')

BEGIN

    INSERT INTO bitacora (
        tabla,
        accion,
        descripcion
    )

    VALUES (
        'orden_trabajo',
        'UPDATE',
        'Orden ' || NEW.id_orden || ' actualizada'
    );

END;


-- ============================================================
-- FIN DEL SCRIPT
-- TALLER MECANICO RETAMAL HERMANOS
-- ============================================================
