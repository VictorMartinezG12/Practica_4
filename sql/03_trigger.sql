-- Practica 4 - Sesion 4, Actividad 1
-- Trigger que impide almacenar secuencias con menos de 100 bases

CREATE OR REPLACE FUNCTION validar_longitud_secuencia()
RETURNS TRIGGER AS $$
BEGIN
    IF LENGTH(NEW.secuencia) < 100 THEN
        RAISE EXCEPTION 'La secuencia % tiene solo % bases; se requieren al menos 100.',
            NEW.accession, LENGTH(NEW.secuencia);
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_validar_longitud ON secuencias;

CREATE TRIGGER trg_validar_longitud
    BEFORE INSERT OR UPDATE ON secuencias
    FOR EACH ROW
    EXECUTE FUNCTION validar_longitud_secuencia();
