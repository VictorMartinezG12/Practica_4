-- Practica 4 - Sesion 3
-- Actividad 1, 2 y 3: consultas de longitud, funcion GC% y vista comparacion_gc

-- ============================================================
-- Actividad 1: longitud de cada secuencia + promedio y extremos por especie
-- ============================================================

-- Longitud de cada secuencia individual
SELECT
    e.nombre_cientifico,
    s.accession,
    s.longitud
FROM secuencias s
JOIN especies e ON e.id_especie = s.id_especie
ORDER BY e.nombre_cientifico;

-- Promedio, minimo y maximo de longitud por especie
SELECT
    e.nombre_cientifico,
    COUNT(*)          AS num_secuencias,
    AVG(s.longitud)    AS longitud_promedio,
    MIN(s.longitud)    AS longitud_minima,
    MAX(s.longitud)    AS longitud_maxima
FROM secuencias s
JOIN especies e ON e.id_especie = s.id_especie
GROUP BY e.nombre_cientifico
ORDER BY e.nombre_cientifico;


-- ============================================================
-- Actividad 2: funcion para calcular el porcentaje de bases GC
-- ============================================================

CREATE OR REPLACE FUNCTION calcular_gc(secuencia TEXT)
RETURNS NUMERIC AS $$
DECLARE
    total_bases   INTEGER;
    total_gc      INTEGER;
BEGIN
    total_bases := LENGTH(secuencia);
    IF total_bases = 0 THEN
        RETURN 0;
    END IF;

    total_gc := (LENGTH(secuencia) - LENGTH(REPLACE(REPLACE(UPPER(secuencia), 'G', ''), 'C', '')));

    RETURN ROUND((total_gc::NUMERIC / total_bases) * 100, 2);
END;
$$ LANGUAGE plpgsql IMMUTABLE;

-- Prueba rapida de la funcion
SELECT accession, calcular_gc(secuencia) AS gc_porcentaje
FROM secuencias;


-- ============================================================
-- Actividad 3: vista comparacion_gc (especie, ID, GC%)
-- ============================================================

CREATE OR REPLACE VIEW comparacion_gc AS
SELECT
    e.nombre_cientifico AS especie,
    s.accession          AS id_secuencia,
    s.longitud,
    calcular_gc(s.secuencia) AS gc_porcentaje
FROM secuencias s
JOIN especies e ON e.id_especie = s.id_especie
ORDER BY gc_porcentaje DESC;

-- Consultar la vista
SELECT * FROM comparacion_gc;
