"""Modulo C: busqueda lineal y busqueda binaria, contando los pasos.

Un paso es revisar un elemento (un nodo o una posicion del arreglo).
"""


def busqueda_lineal(lista, documento):
    """Busca en la lista doble. Devuelve (nodo, pasos); nodo es None si no
    esta. Peor caso: n pasos."""
    pasos = 0
    actual = lista.cabeza
    while actual is not None:
        pasos += 1
        if actual.cliente["documento"] == documento:
            return actual, pasos
        actual = actual.siguiente
    return None, pasos


def busqueda_binaria(arreglo, valor):
    """Busca en un arreglo ordenado. Devuelve (posicion, pasos); posicion es
    -1 si no esta. Peor caso: piso(log2 n) + 1 pasos."""
    pasos = 0
    inicio = 0
    fin = len(arreglo) - 1
    while inicio <= fin:
        pasos += 1
        medio = (inicio + fin) // 2
        if arreglo[medio] == valor:
            return medio, pasos
        if arreglo[medio] < valor:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1, pasos
