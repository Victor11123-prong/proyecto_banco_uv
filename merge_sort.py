"""Modulo D: Merge Sort propio (sin sorted ni list.sort) y exportar a CSV."""
import csv


def merge_sort(arreglo, clave):
    """Devuelve (arreglo ordenado, comparaciones). 'clave' es una funcion
    que dice por que dato se ordena."""
    if len(arreglo) <= 1:
        return arreglo[:], 0

    # Dividir
    medio = len(arreglo) // 2
    # Vencer: dos subproblemas de tamano n/2
    izquierda, comp_izq = merge_sort(arreglo[:medio], clave)
    derecha, comp_der = merge_sort(arreglo[medio:], clave)
    # Combinar: Theta(n)
    mezcla, comp_mezcla = mezclar(izquierda, derecha, clave)
    return mezcla, comp_izq + comp_der + comp_mezcla


def mezclar(izquierda, derecha, clave):
    resultado = []
    comparaciones = 0
    i = 0
    j = 0
    while i < len(izquierda) and j < len(derecha):
        comparaciones += 1
        # Con <= los empates quedan en el orden original (es estable)
        if clave(izquierda[i]) <= clave(derecha[j]):
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    # Uno de los dos lados todavia puede tener elementos
    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1
    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1
    return resultado, comparaciones


# ---------- claves para ordenar ----------

def sin_tildes(texto):
    """Python pone 'Álvarez' despues de 'Zapata' por el codigo de la tilde.
    Aqui se cambian esas letras para que el orden alfabetico sea correcto."""
    texto = texto.lower()
    cambios = {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u",
               "ñ": "n~"}  # '~' va despues de la 'z', asi la ñ sigue a la n
    for letra in cambios:
        texto = texto.replace(letra, cambios[letra])
    return texto


def clave_nombre(cliente):
    return (sin_tildes(cliente["apellidos"]), sin_tildes(cliente["nombre"]))


def clave_documento(cliente):
    return cliente["documento"]


def clave_saldo(cuenta):
    return cuenta["saldo"]


# ---------- exportar ----------

def exportar_csv(ruta, filas, columnas):
    # utf-8-sig es para que Excel muestre bien las tildes
    with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)
