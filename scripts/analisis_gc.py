"""
Practica 4 - Sesion 4, Actividad 2
Consulta la vista comparacion_gc en PostgreSQL, genera un grafico de barras
comparando el %GC entre especies y exporta los resultados a .csv.
"""
import csv
import os

import matplotlib.pyplot as plt
import psycopg2

BASE_DIR = os.path.join(os.path.dirname(__file__), "..")
CSV_SALIDA = os.path.join(BASE_DIR, "data", "comparacion_gc.csv")
GRAFICO_SALIDA = os.path.join(BASE_DIR, "data", "grafico_gc.png")


def consultar_comparacion_gc():
    conn = psycopg2.connect(dbname="genetica_comparada")
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT especie, id_secuencia, longitud, gc_porcentaje "
                "FROM comparacion_gc ORDER BY gc_porcentaje DESC;"
            )
            filas = cur.fetchall()
    finally:
        conn.close()
    return filas


def exportar_csv(filas):
    with open(CSV_SALIDA, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["especie", "id_secuencia", "longitud", "gc_porcentaje"])
        writer.writerows(filas)
    print(f"CSV generado: {CSV_SALIDA}")


def graficar(filas):
    especies = [f[0] for f in filas]
    gc_valores = [float(f[3]) for f in filas]

    plt.figure(figsize=(7, 5))
    barras = plt.bar(especies, gc_valores, color=["#4C72B0", "#DD8452"])
    plt.ylabel("% GC")
    plt.title("Comparación de contenido GC (gen COI)")
    plt.ylim(0, max(gc_valores) + 10)

    for barra, valor in zip(barras, gc_valores):
        plt.text(barra.get_x() + barra.get_width() / 2, valor + 0.5,
                  f"{valor}%", ha="center")

    plt.tight_layout()
    plt.savefig(GRAFICO_SALIDA, dpi=150)
    print(f"Gráfico generado: {GRAFICO_SALIDA}")


def main():
    filas = consultar_comparacion_gc()
    for especie, id_secuencia, longitud, gc in filas:
        print(f"{especie} ({id_secuencia}): {longitud} pb, GC = {gc}%")

    exportar_csv(filas)
    graficar(filas)


if __name__ == "__main__":
    main()
