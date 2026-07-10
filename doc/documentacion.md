# Práctica 4 – Genética Comparada

## Recurso inicial obligatorio

Antes de comenzar, descarga dos archivos `.fasta` con secuencias genéticas reales desde la plataforma NCBI o Ensembl.

Puedes elegir entre especies de interés agropecuario como:
- Plantas (ej. maíz, cacao, arroz)
- Insectos polinizadores o plagas
- Animales de granja

Guarda los archivos como:
- `especie1.fasta`
- `especie2.fasta`

**Respuesta:**

Se seleccionaron dos especies de interés agropecuario, contrastando un polinizador con una plaga agrícola relevante para la región (Ecuador/Latinoamérica), usando el gen mitocondrial **COI (Cytochrome c oxidase subunit I)** como marcador común, por ser un gen de "código de barras genético" estándar, corto y bien documentado en ambas especies.

Fuente: NCBI Nucleotide (https://www.ncbi.nlm.nih.gov/nuccore)

| Archivo | Especie | Rol | Accession | Longitud |
|---|---|---|---|---|
| `data/especie1.fasta` | *Apis mellifera* (abeja) | Polinizador | PV080573.1 | 659 bp |
| `data/especie2.fasta` | *Spodoptera frugiperda* (gusano cogollero del maíz) | Plaga agrícola | MT324067.1 | 667 bp |

Ambos archivos contienen una secuencia parcial del gen COI (subunidad 1 de la citocromo c oxidasa), de origen mitocondrial, y fueron descargados en formato FASTA directamente desde el registro de GenBank de cada especie.

---

## SESIÓN 1 – Tema 1: Bases de datos biológicas de acceso abierto

### Actividades

**Actividad 1:** Investigar y comparar fuentes abiertas de datos biológicos.
- Busca en NCBI, Ensembl, EBI.
- Anota tipos de datos, formatos y especies disponibles.

**Respuesta:**

| Plataforma | ¿Qué es? | Tipos de datos | Formatos principales | Especies / cobertura |
|---|---|---|---|---|
| **NCBI** (National Center for Biotechnology Information, EE.UU.) | Repositorio biomédico y genómico del gobierno de EE.UU. (parte de la NIH). Integra decenas de bases de datos bajo un solo buscador (Entrez). | Secuencias de nucleótidos (Nucleotide), proteínas (Protein), genes (Gene), genomas completos (Genome/Assembly), variantes (dbSNP, ClinVar), estructuras 3D (Structure), literatura científica (PubMed), taxonomía (Taxonomy), expresión génica (GEO). | FASTA, GenBank flat file (.gb), XML, ASN.1, GFF3, VCF. Ofrece además una API (E-utilities) para descarga programática. | Prácticamente cualquier organismo secuenciado (millones de especies, desde virus y bacterias hasta plantas, insectos y vertebrados). Es la base de datos más amplia y "generalista". |
| **Ensembl** (EMBL-EBI, Reino Unido) | Proyecto de anotación automática de genomas. Combina la secuencia genómica con anotaciones de genes, variantes y regiones regulatorias, con navegador gráfico (genome browser). | Ensamblajes genómicos completos, anotación de genes/transcritos/proteínas, genómica comparada (ortólogos/parálogos entre especies), variación genética, datos regulatorios. | FASTA, GTF/GFF3 (anotaciones), VCF (variantes), BED, EPO/MAF (alineamientos comparativos). API REST y BioMart para consultas programáticas. | Ensembl "clásico" se enfoca en vertebrados (~300+ especies). **Ensembl Genomes** (desde 2009) amplía a plantas, hongos, invertebrados, bacterias y protistas — sumando junto a Ensembl más de 50.000 genomas en total. Muy fuerte en especies agropecuarias y modelo. |
| **EBI** (European Bioinformatics Institute, parte de EMBL) | Instituto europeo que alberga múltiples recursos bioinformáticos (Ensembl es uno de ellos). Es el "paraguas" institucional detrás de varias bases de datos europeas. | Secuencias (ENA – European Nucleotide Archive, equivalente europeo de GenBank), proteínas (UniProt), estructuras (PDBe), expresión génica (Expression Atlas), interacciones proteína-proteína (IntAct), rutas metabólicas (Reactome), pequeñas moléculas (ChEBI), enfermedades (Open Targets). | FASTA, formato EMBL flat file, mmCIF/PDB, VCF, mzML (proteómica), OWL/OBO (ontologías). También ofrece APIs REST. | Cobertura muy amplia: desde microorganismos hasta humano, con fuerte enfoque en datos clínicos, proteómicos y de expresión, además de genómica. Comparte infraestructura y datos con NCBI mediante el consorcio INSDC (intercambio diario entre GenBank, ENA y DDBJ). |

**Conclusión de la comparación:** las tres plataformas están interconectadas (NCBI, ENA/EBI y DDBJ sincronizan sus datos de secuencias mediante el consorcio INSDC), por lo que una misma secuencia (como el gen COI usado en este trabajo) puede encontrarse en cualquiera de ellas con el mismo número de accesión o uno equivalente. Para este proyecto se usó **NCBI** por tener la interfaz más directa para descargar FASTA individuales de genes específicos.

**Actividad 2:** Analizar los archivos `.fasta` descargados.
- Identifica: ID, encabezado, cadena de secuencia y longitud.

**Respuesta:**

Estructura de un archivo FASTA: la primera línea es el **encabezado** (empieza con `>`), que contiene el **ID/accession** seguido de una descripción; las líneas siguientes son la **cadena de secuencia** (bases nucleotídicas A/T/G/C), partida en bloques de 70 caracteres por línea.

| Archivo | ID (accession) | Encabezado completo | Longitud de la secuencia | Fragmento inicial |
|---|---|---|---|---|
| `especie1.fasta` | `PV080573.1` | Apis mellifera voucher UHIM.BRU_04591 cytochrome oxidase subunit 1 (COI) gene, partial cds; mitochondrial | 659 pb | `GATCTTGTATATTATTCTAGCTTTATGATCTGGAATATTAGGTTCATCAATGAGACTTAT...` |
| `especie2.fasta` | `MT324067.1` | Spodoptera frugiperda voucher am14016 cytochrome oxidase subunit 1 (COI) gene, partial cds; mitochondrial | 667 pb | `AACATTATATTTTATTTTTGGAATTTGAGCAGGAATAGTAGGTACTTCTTTAAGTTTATT...` |

Ambas secuencias corresponden a un fragmento parcial (partial cds) del gen mitocondrial COI, del mismo tipo de marcador molecular, lo que las hace directamente comparables entre especies (base para el cálculo de %GC en la Sesión 3).

**Actividad 3:** Diseñar un modelo relacional para guardar secuencias genéticas.
- Incluye al menos dos tablas: una para especies y otra para las secuencias.

**Respuesta:**

Se diseñó un modelo con relación **1:N** entre `especies` y `secuencias` (una especie puede tener varias secuencias registradas, pero cada secuencia pertenece a una única especie):

**Tabla `especies`**
| Campo | Tipo | Restricción |
|---|---|---|
| id_especie | SERIAL | PK |
| nombre_cientifico | VARCHAR(100) | UNIQUE, NOT NULL |
| nombre_comun | VARCHAR(100) | |
| tipo_organismo | VARCHAR(50) | ej. "Polinizador", "Plaga agrícola" |

**Tabla `secuencias`**
| Campo | Tipo | Restricción |
|---|---|---|
| id_secuencia | SERIAL | PK |
| id_especie | INTEGER | FK → especies(id_especie) |
| accession | VARCHAR(20) | UNIQUE, NOT NULL |
| gen | VARCHAR(50) | ej. "COI" |
| encabezado | TEXT | descripción completa del FASTA |
| secuencia | TEXT | cadena de bases (ATGC) |
| longitud | INTEGER | pares de bases |
| fecha_carga | TIMESTAMP | DEFAULT NOW() |

### Producto
Diagrama entidad-relación (ER).

**Respuesta:**

Diagrama elaborado en Lucidchart, exportado como imagen:

![Diagrama ER: ESPECIES a SECUENCIAS (1:N)](diagrama_er.png)

`ESPECIES` (PK `id_especie`) se relaciona 1:N con `SECUENCIAS` (PK `id_secuencia`, FK `id_especie`) — una especie puede tener varias secuencias, cada secuencia pertenece a una sola especie.

### Reflexión
¿Por qué es necesario almacenar estos datos en una base estructurada?

**Respuesta:**

Los archivos `.fasta` sueltos son simples archivos de texto: sirven para transportar una secuencia, pero no permiten filtrar, comparar ni relacionar datos de forma eficiente (por ejemplo, "todas las secuencias de una especie con más de 600 pb" o "promedio de %GC por especie"). Al normalizar los datos en tablas relacionales se gana:

- **Integridad**: cada secuencia queda ligada a una especie válida mediante clave foránea, evitando datos huérfanos o inconsistentes.
- **Consultabilidad**: SQL permite filtrar, agregar (promedios, máximos/mínimos) y unir información entre especies y secuencias en segundos, algo impráctico manejando archivos de texto manualmente.
- **Escalabilidad**: si se agregan más especies o miles de secuencias, la estructura no cambia — solo crecen las filas.
- **Trazabilidad**: campos como `fecha_carga` permiten auditar cuándo se incorporó cada dato.
- **Reutilización**: la misma base puede alimentar funciones SQL, vistas y scripts Python (como se hará en las siguientes sesiones) sin reprocesar los archivos originales.

---

## SESIÓN 2 – Tema 2: Importación y migración de datos biológicos

### Actividades

**Actividad 1:** Crear la base de datos `genetica_comparada` en PostgreSQL.
- Implementar las tablas del modelo relacional anterior.

**Respuesta:**

Se creó la base de datos `genetica_comparada` en PostgreSQL 16 y se implementaron las dos tablas del modelo relacional definido en la Sesión 1, mediante el script `sql/01_crear_bd.sql`:

```sql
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
```

Comando de creación de la base de datos: `createdb -O victor genetica_comparada`. Verificado con `\dt` en psql, mostrando ambas tablas creadas correctamente en el esquema `public`.

**Actividad 2:** Leer los archivos `.fasta` con Python desde PyCharm.
- Crear un script que extraiga el ID, la secuencia y la especie.

**Respuesta:**

Se creó el script `scripts/extraer_fasta.py` (solo con librerías estándar de Python, sin dependencias externas), que:
1. Lee cada archivo `.fasta` de `data/`.
2. Separa el encabezado (línea que empieza con `>`) del resto de la secuencia.
3. Extrae el **accession/ID** (primer token del encabezado) y la **especie** (género + especie, siguientes dos tokens).
4. Concatena las líneas restantes para reconstruir la **secuencia completa** y calcula su longitud.

Salida al ejecutar `python3 scripts/extraer_fasta.py`:

```
Archivo: especie1.fasta
  ID (accession): PV080573.1
  Especie: Apis mellifera
  Longitud: 659 pb

Archivo: especie2.fasta
  ID (accession): MT324067.1
  Especie: Spodoptera frugiperda
  Longitud: 667 pb
```

Nota: el nombre común y el tipo de organismo (polinizador/plaga) no vienen en el encabezado FASTA, por lo que se definieron manualmente en un diccionario `ESPECIES_INFO` dentro del script, ya que son solo 2 especies conocidas de antemano.

**Actividad 3:** Convertir los datos a `.csv` y cargarlos en PostgreSQL usando pgAdmin.

**Respuesta:**

El script `scripts/extraer_fasta.py` se amplió con una función `exportar_csv()` que genera dos archivos en `data/`:

- **`especies.csv`**: `id_especie, nombre_cientifico, nombre_comun, tipo_organismo` (2 filas).
- **`secuencias.csv`**: `id_especie, accession, gen, encabezado, secuencia, longitud` (2 filas, una por gen COI).

La carga a PostgreSQL se hizo con el comando `\copy` de psql (equivalente por línea de comandos a usar la herramienta *Import/Export Data* de pgAdmin, que también fue validada como opción disponible en el sistema — `pgadmin4-desktop` instalado):

```sql
\copy especies(id_especie, nombre_cientifico, nombre_comun, tipo_organismo) FROM 'data/especies.csv' WITH (FORMAT csv, HEADER true);
\copy secuencias(id_especie, accession, gen, encabezado, secuencia, longitud) FROM 'data/secuencias.csv' WITH (FORMAT csv, HEADER true);
```

Tras la carga, se reajustaron las secuencias `SERIAL` (`especies_id_especie_seq`, `secuencias_id_secuencia_seq`) con `setval()` al máximo ID insertado, ya que se cargaron los IDs de forma explícita desde el CSV.

### Producto
Base de datos funcional con secuencias de ambas especies.

**Respuesta:**

Verificación final en `genetica_comparada`:

```
-- SELECT * FROM especies;
 id_especie |   nombre_cientifico   |       nombre_comun        | tipo_organismo
------------+-----------------------+---------------------------+----------------
          1 | Apis mellifera        | Abeja                     | Polinizador
          2 | Spodoptera frugiperda | Gusano cogollero del maiz | Plaga agricola

-- SELECT id_secuencia, id_especie, accession, gen, longitud FROM secuencias;
 id_secuencia | id_especie | accession  | gen | longitud
--------------+------------+------------+-----+----------
            1 |          1 | PV080573.1 | COI |      659
            2 |          2 | MT324067.1 | COI |      667
```

Base de datos funcional con las secuencias de ambas especies correctamente relacionadas mediante `id_especie`.

### Reflexión
¿Qué problemas se pueden presentar al cargar secuencias genéticas?, ¿cómo los resolviste?

**Respuesta:**

- **Falta de metadatos en el FASTA**: el encabezado trae el accession y el nombre científico, pero no el nombre común ni si la especie es polinizador o plaga. Se resolvió definiendo manualmente ese mapeo en el script (`ESPECIES_INFO`), válido para un set pequeño y conocido de especies, pero que no escalaría bien a cientos de especies (ahí se necesitaría cruzar con la base Taxonomy de NCBI).
- **Relación entre tablas al cargar por CSV**: la tabla `secuencias` depende de una clave foránea (`id_especie`) que debe existir previamente en `especies`. Se resolvió cargando primero `especies.csv` y luego `secuencias.csv`, y generando ambos CSV con IDs consistentes desde el mismo script en vez de asignarlos a mano.
- **Secuencias `SERIAL` desincronizadas**: al insertar manualmente los IDs (en vez de dejar que PostgreSQL los autogenere), la secuencia interna del `SERIAL` no avanza sola y un futuro `INSERT` sin ID explícito podría chocar con un ID ya usado. Se resolvió ejecutando `setval()` sobre ambas secuencias después de la carga.
- **Texto largo en una sola columna**: la secuencia completa (cientos de caracteres) va en un solo campo `TEXT` sin saltos de línea; hubo que asegurarse de que el script de extracción concatenara correctamente las líneas del FASTA (que vienen partidas cada 70 caracteres) antes de escribir el CSV, para no guardar la secuencia fragmentada.

---

## SESIÓN 3 – Tema 3: Aplicación de SQL en el análisis biológico

### Actividades

**Actividad 1:** Consultar con SQL la longitud de cada secuencia.
- Comparar promedios y valores extremos por especie.

**Respuesta:**

Script: `sql/02_analisis_sql.sql`.

```sql
SELECT e.nombre_cientifico, s.accession, s.longitud
FROM secuencias s
JOIN especies e ON e.id_especie = s.id_especie
ORDER BY e.nombre_cientifico;

SELECT e.nombre_cientifico, COUNT(*) AS num_secuencias,
       AVG(s.longitud) AS longitud_promedio,
       MIN(s.longitud) AS longitud_minima,
       MAX(s.longitud) AS longitud_maxima
FROM secuencias s
JOIN especies e ON e.id_especie = s.id_especie
GROUP BY e.nombre_cientifico
ORDER BY e.nombre_cientifico;
```

Resultado:

```
   nombre_cientifico   | accession  | longitud
-----------------------+------------+----------
 Apis mellifera        | PV080573.1 |      659
 Spodoptera frugiperda | MT324067.1 |      667

   nombre_cientifico   | num_secuencias | longitud_promedio | longitud_minima | longitud_maxima
-----------------------+----------------+--------------------+------------------+-----------------
 Apis mellifera        |              1 |                659 |              659 |             659
 Spodoptera frugiperda |              1 |                667 |              667 |             667
```

Con una sola secuencia por especie, el promedio coincide con el único valor (min=max=promedio). La consulta con `GROUP BY` queda lista para escalar automáticamente si se cargaran más secuencias por especie.

**Actividad 2:** Crear una función SQL para calcular el porcentaje de bases GC.

**Respuesta:**

```sql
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
```

La función cuenta las bases G y C eliminándolas de la cadena y comparando la diferencia de longitud, y calcula el porcentaje respecto al total. Resultado de prueba (validado también de forma independiente con Python, coincidiendo exactamente):

```
 accession  | gc_porcentaje
------------+---------------
 PV080573.1 |         25.80
 MT324067.1 |         29.24
```

**Actividad 3:** Crear una vista `comparacion_gc` que muestre especie, ID y GC%.

**Respuesta:**

```sql
CREATE OR REPLACE VIEW comparacion_gc AS
SELECT
    e.nombre_cientifico AS especie,
    s.accession          AS id_secuencia,
    s.longitud,
    calcular_gc(s.secuencia) AS gc_porcentaje
FROM secuencias s
JOIN especies e ON e.id_especie = s.id_especie
ORDER BY gc_porcentaje DESC;
```

Resultado de `SELECT * FROM comparacion_gc;`:

```
        especie        | id_secuencia | longitud | gc_porcentaje
-----------------------+--------------+----------+---------------
 Spodoptera frugiperda | MT324067.1   |      667 |         29.24
 Apis mellifera        | PV080573.1   |      659 |         25.80
```

### Producto
Script SQL con funciones y vista creada.

**Respuesta:**

Todo el código de esta sesión está en `sql/02_analisis_sql.sql`: consultas de longitud (individual y agregada), la función `calcular_gc()` y la vista `comparacion_gc`, ejecutados y verificados contra la base `genetica_comparada`.

### Reflexión
¿Qué especie tiene mayor contenido GC?, ¿qué podría implicar esto en su adaptabilidad?

**Respuesta:**

**Spodoptera frugiperda** (29.24%) tiene mayor contenido GC que **Apis mellifera** (25.80%) en el fragmento del gen COI analizado. Un mayor porcentaje de bases GC implica enlaces de hidrógeno más fuertes (G-C forma 3 puentes de hidrógeno frente a los 2 de A-T), lo que suele traducirse en mayor estabilidad térmica del ADN. Esto podría relacionarse con una mayor tolerancia a condiciones ambientales de estrés (como temperaturas más altas) y podría ser un factor —entre muchos otros genéticos y ecológicos— detrás de la notable capacidad de *S. frugiperda* para adaptarse y dispersarse rápidamente como plaga invasora en distintos climas agrícolas. Cabe aclarar que esta es una observación puntual sobre un único gen mitocondrial corto (COI) en una sola secuencia por especie, por lo que no es concluyente a nivel genómico completo — para una conclusión robusta se necesitarían más secuencias y genes por especie.

---

## SESIÓN 4 – Tema 3: Aplicación de SQL en el análisis biológico

### Actividades

**Actividad 1:** Crear un trigger que impida almacenar secuencias con menos de 100 bases.

**Respuesta:**

Script: `sql/03_trigger.sql`.

```sql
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

CREATE TRIGGER trg_validar_longitud
    BEFORE INSERT OR UPDATE ON secuencias
    FOR EACH ROW
    EXECUTE FUNCTION validar_longitud_secuencia();
```

**Pruebas realizadas:**
- Intento de insertar una secuencia de 8 bases (`ATGCATGC`) → **rechazado** con error: `La secuencia TEST.1 tiene solo 8 bases; se requieren al menos 100.`
- Intento de insertar una secuencia de 120 bases → **aceptado** correctamente (se insertó y luego se eliminó el registro de prueba, ya que era solo para validar el trigger).

El trigger se ejecuta `BEFORE INSERT OR UPDATE`, por lo que también protege contra una actualización posterior que deje una secuencia corta, no solo contra la inserción inicial.

**Actividad 2:** Crear un script en Python para consultar la vista `comparacion_gc`.
- Convertir los resultados en un gráfico de barras y exportarlos a `.csv`.

**Respuesta:**

Script: `scripts/analisis_gc.py` (requiere `psycopg2-binary` y `matplotlib`, instalados en el entorno virtual `venv/` del proyecto). El script:
1. Se conecta a `genetica_comparada` con `psycopg2` y consulta `SELECT * FROM comparacion_gc`.
2. Exporta el resultado a `data/comparacion_gc.csv`.
3. Genera un gráfico de barras comparando el %GC por especie, guardado en `data/grafico_gc.png`.

Salida en consola:
```
Spodoptera frugiperda (MT324067.1): 667 pb, GC = 29.24%
Apis mellifera (PV080573.1): 659 pb, GC = 25.80%
CSV generado: data/comparacion_gc.csv
Gráfico generado: data/grafico_gc.png
```

El gráfico (`data/grafico_gc.png`) muestra dos barras: *Spodoptera frugiperda* con 29.24% GC y *Apis mellifera* con 25.80% GC, con las etiquetas de porcentaje sobre cada barra.

**Actividad 3:** Elaborar un informe comparativo entre las dos especies.
- Destacar diferencias genéticas observadas.

**Respuesta:**

Informe completo redactado en `doc/informe_final.md`, con introducción, metodología, tabla de resultados, gráfico comparativo, diferencias genéticas observadas (%GC: 29.24% en *S. frugiperda* vs 25.80% en *A. mellifera*), discusión y conclusión orientada a la toma de decisiones agroproductivas.

### Producto
Script Python + gráfico + archivo CSV + informe escrito.

**Respuesta:**

Entregables de la Sesión 4:
- `sql/03_trigger.sql` — función y trigger de validación de longitud mínima.
- `scripts/analisis_gc.py` — script Python que consulta `comparacion_gc`.
- `data/grafico_gc.png` — gráfico de barras comparativo.
- `data/comparacion_gc.csv` — resultados exportados.
- `doc/informe_final.md` — informe comparativo escrito.

### Reflexión
¿Cómo estos análisis pueden apoyar en la toma de decisiones agroproductivas?

**Respuesta:**

Un flujo de trabajo como este —bases de datos abiertas → base de datos relacional → funciones/vistas SQL → visualización en Python— permite convertir datos genéticos crudos en información accionable para el sector agropecuario. Concretamente: identificación rápida de plagas mediante código de barras genético (útil en cuarentena fitosanitaria y detección temprana), monitoreo de la diversidad genética de poblaciones de plagas para anticipar resistencia a insecticidas, protección de polinizadores nativos frente a especies invasoras o híbridas, y la posibilidad de escalar el mismo sistema (base de datos + funciones + scripts) a muchas más especies y muestras sin rediseñar el proceso desde cero, apoyando así decisiones de manejo integrado de plagas y conservación con base científica y reproducible.

---

## Entregables Finales

- Diagrama entidad-relación
- Base de datos PostgreSQL funcional
- Script Python para carga y análisis
- Script SQL con funciones, consultas y vistas
- Gráfico de visualización
- Informe final comparativo

**Respuesta:**

| Entregable | Ubicación |
|---|---|
| Diagrama entidad-relación | `doc/documentacion.md` (Sesión 1, diagrama Mermaid) |
| Base de datos PostgreSQL funcional | `genetica_comparada` (tablas `especies`, `secuencias`, vista `comparacion_gc`, función `calcular_gc`, trigger `trg_validar_longitud`) |
| Scripts Python | `scripts/extraer_fasta.py` (lectura FASTA + export CSV), `scripts/analisis_gc.py` (consulta + gráfico) |
| Script SQL | `sql/01_crear_bd.sql`, `sql/02_analisis_sql.sql`, `sql/03_trigger.sql` |
| Gráfico de visualización | `data/grafico_gc.png` |
| Informe final comparativo | `doc/informe_final.md` |
| Archivos fuente / datos | `data/especie1.fasta`, `data/especie2.fasta`, `data/especies.csv`, `data/secuencias.csv`, `data/comparacion_gc.csv` |

---

## Criterios sugeridos de evaluación

- 30% desarrollo técnico
- 30% interpretación de resultados
- 20% calidad del informe
- 20% organización y entrega
