"""Evidencia empirica: pasos medidos contra lo que predice la teoria.

Usa clientes inventados en memoria, no toca la base de datos.
"""
import math
import random

from busquedas import busqueda_binaria, busqueda_lineal
from lista_doble import ListaDoble
from merge_sort import clave_documento, merge_sort

TAMANOS = [50, 100, 500, 1000, 5000, 10000]
BUSQUEDAS = 200  # busquedas al azar para sacar el promedio
COLUMNAS = ["n", "lineal_promedio", "lineal_peor", "log2_n",
            "binaria_promedio", "binaria_peor", "n_log2_n",
            "merge_comparaciones"]


def medir(n, azar):
    clientes = []
    lista = ListaDoble()
    for documento in azar.sample(range(10000000, 99999999), n):
        cliente = {"documento": documento}
        clientes.append(cliente)
        lista.insertar(cliente)

    ordenados, comparaciones = merge_sort(clientes, clave_documento)
    documentos = [cliente["documento"] for cliente in ordenados]

    # Promedio buscando documentos que si existen
    suma_lineal = 0
    suma_binaria = 0
    for i in range(BUSQUEDAS):
        documento = azar.choice(documentos)
        suma_lineal += busqueda_lineal(lista, documento)[1]
        suma_binaria += busqueda_binaria(documentos, documento)[1]

    # Peor caso: un documento que no esta y es mayor que todos
    no_existe = 100000000
    return {"n": n,
            "lineal_promedio": round(suma_lineal / BUSQUEDAS, 1),
            "lineal_peor": busqueda_lineal(lista, no_existe)[1],
            "log2_n": round(math.log2(n), 2),
            "binaria_promedio": round(suma_binaria / BUSQUEDAS, 1),
            "binaria_peor": busqueda_binaria(documentos, no_existe)[1],
            "n_log2_n": round(n * math.log2(n)),
            "merge_comparaciones": comparaciones}


def comparar():
    azar = random.Random(1)
    return [medir(n, azar) for n in TAMANOS]


def mostrar(filas):
    print("       |   BUSQUEDA LINEAL   |     BUSQUEDA BINARIA      |"
          "      MERGE SORT")
    print("     n | promedio  peor caso | log2(n) promedio peor caso|"
          " n*log2(n) comparac.")
    print("-" * 78)
    for f in filas:
        print(f"{f['n']:>6} | {f['lineal_promedio']:>8} {f['lineal_peor']:>10} |"
              f" {f['log2_n']:>7} {f['binaria_promedio']:>8}"
              f" {f['binaria_peor']:>9} |"
              f" {f['n_log2_n']:>9} {f['merge_comparaciones']:>9}")
