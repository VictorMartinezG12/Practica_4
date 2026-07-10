

CREATE TABLE IF NOT EXISTS especies (
    id_especie      SERIAL PRIMARY KEY,
    nombre_cientifico  VARCHAR(100) UNIQUE NOT NULL,
    nombre_comun       VARCHAR(100),
    tipo_organismo     VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS secuencias (
    id_secuencia    SERIAL PRIMARY KEY,
    id_especie      INTEGER NOT NULL REFERENCES especies(id_especie),
    accession       VARCHAR(20) UNIQUE NOT NULL,
    gen             VARCHAR(50),
    encabezado      TEXT,
    secuencia       TEXT NOT NULL,
    longitud        INTEGER,
    fecha_carga     TIMESTAMP DEFAULT NOW()
);
