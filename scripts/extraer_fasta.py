"""
Practica 4 - Sesion 2, Actividades 2 y 3
Lee los archivos .fasta de data/, extrae ID (accession), especie y secuencia,
y los exporta a especies.csv y secuencias.csv listos para cargar en PostgreSQL
con pgAdmin.
"""
import csv
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# Metadatos que no vienen en el encabezado FASTA y se conocen de antemano
# (id_especie coincide con el orden en que se cargaran en la tabla especies)
ESPECIES_INFO = {
    "Apis mellifera": {
        "id_especie": 1,
        "nombre_comun": "Abeja",
        "tipo_organismo": "Polinizador",
    },
    "Spodoptera frugiperda": {
        "id_especie": 2,
        "nombre_comun": "Gusano cogollero del maiz",
        "tipo_organismo": "Plaga agricola",
    },
}


def leer_fasta(ruta):
    """Lee un archivo .fasta de un solo registro y devuelve un dict con
    accession, encabezado completo, especie (genero + especie) y secuencia."""
    with open(ruta, encoding="utf-8") as f:
        lineas = [l.rstrip("\n") for l in f if l.strip()]

    encabezado = lineas[0].lstrip(">")
    secuencia = "".join(lineas[1:])

    partes = encabezado.split()
    accession = partes[0]
    especie = " ".join(partes[1:3])  # genero + especie

    return {
        "accession": accession,
        "encabezado": encabezado,
        "especie": especie,
        "secuencia": secuencia,
        "longitud": len(secuencia),
    }


def exportar_csv(registros):
    """Genera especies.csv y secuencias.csv listos para importar en pgAdmin."""
    ruta_especies = os.path.join(DATA_DIR, "especies.csv")
    ruta_secuencias = os.path.join(DATA_DIR, "secuencias.csv")

    # especies.csv: una fila por especie, sin duplicados
    especies_unicas = sorted(
        ESPECIES_INFO.items(), key=lambda item: item[1]["id_especie"]
    )
    with open(ruta_especies, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id_especie", "nombre_cientifico", "nombre_comun", "tipo_organismo"])
        for nombre_cientifico, info in especies_unicas:
            writer.writerow([
                info["id_especie"],
                nombre_cientifico,
                info["nombre_comun"],
                info["tipo_organismo"],
            ])

    # secuencias.csv: una fila por secuencia leida
    with open(ruta_secuencias, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id_especie", "accession", "gen", "encabezado", "secuencia", "longitud"])
        for datos in registros:
            id_especie = ESPECIES_INFO[datos["especie"]]["id_especie"]
            writer.writerow([
                id_especie,
                datos["accession"],
                "COI",
                datos["encabezado"],
                datos["secuencia"],
                datos["longitud"],
            ])

    print(f"Generado: {ruta_especies}")
    print(f"Generado: {ruta_secuencias}")


def main():
    archivos = ["especie1.fasta", "especie2.fasta"]
    registros = []

    for nombre_archivo in archivos:
        ruta = os.path.join(DATA_DIR, nombre_archivo)
        datos = leer_fasta(ruta)
        registros.append(datos)

        print(f"Archivo: {nombre_archivo}")
        print(f"  ID (accession): {datos['accession']}")
        print(f"  Especie: {datos['especie']}")
        print(f"  Longitud: {datos['longitud']} pb")
        print(f"  Secuencia (primeros 60 pb): {datos['secuencia'][:60]}...")
        print()

    exportar_csv(registros)
    return registros


if __name__ == "__main__":
    main()
