# Práctica 4 – Genética comparada

Análisis genético comparativo entre *Apis mellifera* (abeja, polinizador) y
*Spodoptera frugiperda* (gusano cogollero del maíz, plaga agrícola), usando el
gen mitocondrial COI, PostgreSQL y Python.

## Requisitos previos

- PostgreSQL instalado y corriendo (probado con PostgreSQL 16).
- Python 3.10+.
- pgAdmin4 (opcional, solo si prefieren cargar los `.csv` con la interfaz gráfica en vez de `psql`).

## 1. Clonar el repositorio

```bash
git clone https://github.com/VictorMartinezG12/Practica_4.git
cd Practica_4
```

## 2. Crear el entorno virtual de Python e instalar dependencias

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

## 3. Crear tu usuario de PostgreSQL (si no lo tienes)

Los scripts se conectan usando tu **usuario del sistema operativo** como rol de PostgreSQL (autenticación "peer"), así que crea un rol con el mismo nombre que tu usuario de Linux:

```bash
sudo -u postgres createuser --superuser $(whoami)
```

## 4. Crear la base de datos y las tablas

```bash
createdb genetica_comparada
psql -d genetica_comparada -f sql/01_crear_bd.sql
psql -d genetica_comparada -f sql/02_analisis_sql.sql
psql -d genetica_comparada -f sql/03_trigger.sql
```

## 5. Cargar los datos

Regenera los `.csv` a partir de los `.fasta` (o usa los que ya están en `data/`):

```bash
./venv/bin/python scripts/extraer_fasta.py
```

Carga los `.csv` en las tablas (opción rápida por terminal):

```bash
psql -d genetica_comparada -c "\copy especies(id_especie, nombre_cientifico, nombre_comun, tipo_organismo) FROM 'data/especies.csv' WITH (FORMAT csv, HEADER true)"
psql -d genetica_comparada -c "\copy secuencias(id_especie, accession, gen, encabezado, secuencia, longitud) FROM 'data/secuencias.csv' WITH (FORMAT csv, HEADER true)"
```

> Alternativa: usar pgAdmin4 → click derecho en la tabla → **Import/Export Data...** con cada archivo `.csv`.

## 6. Ejecutar el análisis y generar el gráfico

```bash
./venv/bin/python scripts/analisis_gc.py
```

Esto genera `data/comparacion_gc.csv` y `data/grafico_gc.png`.

## Estructura del proyecto

```
data/       Archivos .fasta originales, .csv generados y gráfico de salida
sql/        Scripts SQL: creación de tablas, funciones/vista, trigger
scripts/    Scripts Python: extracción de FASTA y análisis de %GC
doc/        Diagrama entidad-relación y documentación de la guía
```
