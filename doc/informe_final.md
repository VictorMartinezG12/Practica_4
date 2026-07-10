# Informe comparativo: *Apis mellifera* vs *Spodoptera frugiperda*
### Análisis genético mediante el gen mitocondrial COI

## 1. Introducción

Este informe compara genéticamente dos especies de interés agropecuario contrastante: **Apis mellifera** (abeja, polinizador clave para cultivos) y **Spodoptera frugiperda** (gusano cogollero del maíz, una de las plagas más destructivas de la agricultura en Ecuador y Latinoamérica). La comparación se basa en un fragmento del gen mitocondrial **COI (Cytochrome c oxidase subunit I)**, un marcador molecular estándar usado como "código de barras genético" en insectos.

## 2. Metodología

1. Se descargaron las secuencias COI de ambas especies desde **NCBI** (GenBank) en formato FASTA.
2. Se diseñó y creó una base de datos relacional **PostgreSQL** (`genetica_comparada`) con las tablas `especies` y `secuencias`.
3. Un script en **Python** (`scripts/extraer_fasta.py`) procesó los archivos `.fasta`, extrayendo ID, especie y secuencia, y generó los `.csv` cargados a PostgreSQL.
4. Se implementó una función SQL (`calcular_gc`) y una vista (`comparacion_gc`) para calcular el porcentaje de bases Guanina-Citosina (%GC) de cada secuencia.
5. Un segundo script en Python (`scripts/analisis_gc.py`) consultó la vista, generó un gráfico comparativo y exportó los resultados a CSV.
6. Se implementó un trigger de validación en PostgreSQL que impide almacenar secuencias con menos de 100 bases, garantizando la calidad mínima de los datos.

## 3. Resultados

| Especie | Rol agrícola | Accession (NCBI) | Longitud (pb) | % GC |
|---|---|---|---|---|
| *Apis mellifera* | Polinizador | PV080573.1 | 659 | 25.80% |
| *Spodoptera frugiperda* | Plaga agrícola | MT324067.1 | 667 | 29.24% |

![Comparación de %GC](../data/grafico_gc.png)

## 4. Diferencias genéticas observadas

- **Longitud de secuencia**: ambas secuencias son de tamaño comparable (659 y 667 pb), típico de un fragmento parcial del gen COI, lo que confirma que son directamente comparables como el mismo marcador molecular en ambas especies.
- **Contenido GC**: *S. frugiperda* presenta un %GC más alto (29.24%) que *A. mellifera* (25.80%), una diferencia de ~3.4 puntos porcentuales. Ambos valores son relativamente bajos en términos absolutos, lo cual es consistente con lo esperado en ADN mitocondrial de insectos, que suele ser rico en A-T (adenina-timina) en comparación con el ADN nuclear.
- **Composición de bases**: el mayor contenido GC en la plaga sugiere una cadena de ADN mitocondrial ligeramente más estable térmicamente (los enlaces G-C son más fuertes, con 3 puentes de hidrógeno frente a 2 en A-T), aunque esta es solo una observación puntual sobre un gen corto y no representa el genoma completo de la especie.

## 5. Discusión

La diferencia de %GC observada es coherente con la literatura, que reporta que muchas especies de lepidópteros (como *Spodoptera*) tienden a presentar un contenido GC mitocondrial ligeramente superior al de himenópteros como las abejas. Si bien esta diferencia no permite por sí sola explicar la notable capacidad invasiva y de adaptación climática de *S. frugiperda*, es un dato consistente con la robustez molecular que caracteriza a esta plaga, la cual se ha dispersado exitosamente desde América hasta África y Asia en la última década.

Es importante señalar las limitaciones de este análisis: se trabajó con **una sola secuencia por especie** y un **fragmento parcial de un único gen**, por lo que las conclusiones son ilustrativas del flujo de trabajo bioinformático, no definitivas a nivel genómico o poblacional.

## 6. Conclusión y aplicación agroproductiva

Este tipo de análisis —almacenar, consultar y comparar secuencias genéticas de forma estructurada— permite a técnicos y tomadores de decisión agropecuarios:

- Identificar y caracterizar rápidamente plagas mediante código de barras genético (COI), incluso a partir de individuos morfológicamente ambiguos (larvas, huevos, fragmentos).
- Monitorear la variabilidad genética de plagas entre regiones, lo cual es relevante para anticipar resistencia a insecticidas o la llegada de biotipos más agresivos.
- Diferenciar poblaciones de polinizadores nativos de posibles híbridos o especies invasoras, apoyando estrategias de conservación de servicios de polinización.
- Sentar las bases de un sistema de información genética reutilizable (base de datos + funciones SQL + scripts) que puede escalar a más especies, genes y muestras conforme crecen los programas de monitoreo agrícola.

En definitiva, la integración de bases de datos biológicas abiertas, PostgreSQL y Python provee una infraestructura reproducible y escalable para apoyar decisiones informadas en sanidad vegetal, manejo integrado de plagas y conservación de polinizadores.
