"""Banco UV - menu principal."""
import os

import base_datos as bd
import comparacion
from busquedas import busqueda_binaria, busqueda_lineal
from db.crear_bd import RUTA_BD, crear_bd
from lista_doble import ListaDoble
from merge_sort import (clave_documento, clave_nombre, clave_saldo,
                        exportar_csv, merge_sort)

CARPETA_SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "salida")

MENU = """
=============== BANCO UV ===============
 Clientes (lista doble)
  1. Mostrar clientes hacia adelante
  2. Mostrar clientes hacia atras
  3. Consultar un cliente y sus saldos
  4. Agregar cliente
  5. Eliminar cliente
 Cuentas
  6. Agregar cuenta
  7. Eliminar cuenta
  8. Depositar o retirar
  9. Ver movimientos de una cuenta
 Algoritmos
 10. Busqueda lineal por documento
 11. Busqueda binaria por documento
 12. Ordenar clientes por apellidos (CSV)
 13. Ordenar cuentas por saldo (CSV)
 14. Comparar pasos con la teoria
 Base de datos
 15. Volver a generar los datos iniciales
  0. Salir
========================================"""


# ---------- leer datos del teclado ----------

def leer_entero(mensaje, minimo=0):
    while True:
        texto = input(mensaje).strip()
        # isdecimal evita que int() falle con letras o signos, y el limite de
        # 12 digitos evita numeros que no caben en SQLite
        if texto.isdecimal() and len(texto) <= 12 and int(texto) >= minimo:
            return int(texto)
        print(f"  Escriba un numero entero desde {minimo}, sin puntos y de"
              " maximo 12 digitos.")


def leer_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("  Este dato no puede quedar vacio.")


def confirmar(mensaje):
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        if respuesta == "n":
            return False
        print("  Responda s o n.")


def leer_tipo_cuenta():
    opcion = ""
    while opcion not in ("1", "2"):
        opcion = input("Tipo de cuenta (1 = AHORROS, 2 = CORRIENTE): ").strip()
    return "AHORROS" if opcion == "1" else "CORRIENTE"


# ---------- ayudas ----------

def cargar_lista(conexion):
    """Pasa los clientes de la base de datos a la lista doble."""
    lista = ListaDoble()
    for cliente in bd.obtener_clientes(conexion):
        lista.insertar(cliente)
    return lista


def mostrar_clientes(clientes):
    for i, c in enumerate(clientes, start=1):
        print(f"{i:>4}. {c['documento']}  {c['apellidos']}, {c['nombre']}"
              f"  ({c['ciudad']})")
    print("Total:", len(clientes))


def mostrar_datos(conexion, cliente):
    print(f"  Documento: {cliente['documento']}")
    print(f"  Nombre:    {cliente['nombre']} {cliente['apellidos']}")
    print(f"  Ciudad:    {cliente['ciudad']}")
    print(f"  Telefono:  {cliente['telefono']}")
    cuentas = bd.cuentas_de_cliente(conexion, cliente["documento"])
    if not cuentas:
        print("  No tiene cuentas.")
    total = 0
    for c in cuentas:
        print(f"  Cuenta {c['numero']} {c['tipo']:<9} ${c['saldo']:,}")
        total += c["saldo"]
    print(f"  Saldo total: ${total:,}")


def pedir_nodo(lista):
    """Pide un documento y devuelve su nodo, o None si no existe."""
    documento = leer_entero("Documento del cliente: ")
    nodo, pasos = busqueda_lineal(lista, documento)
    if nodo is None:
        print("No existe un cliente con ese documento.")
    return nodo


def pedir_cuenta(conexion):
    """Pide un numero de cuenta y la busca con busqueda binaria."""
    numero = leer_entero("Numero de cuenta: ")
    cuentas, _ = merge_sort(bd.obtener_cuentas(conexion),
                            lambda cuenta: cuenta["numero"])
    numeros = [cuenta["numero"] for cuenta in cuentas]
    posicion, pasos = busqueda_binaria(numeros, numero)
    if posicion == -1:
        print("No existe una cuenta con ese numero.")
        return None
    return cuentas[posicion]


# ---------- opciones del menu ----------

def consultar_cliente(conexion, lista):
    nodo = pedir_nodo(lista)
    if nodo is None:
        return
    mostrar_datos(conexion, nodo.cliente)
    # Con la lista doble se pueden ver los dos vecinos
    if nodo.anterior is not None:
        print("  Nodo anterior: ", nodo.anterior.cliente["documento"])
    if nodo.siguiente is not None:
        print("  Nodo siguiente:", nodo.siguiente.cliente["documento"])


def agregar_cliente(conexion, lista):
    documento = leer_entero("Documento: ", 1)
    nodo, _ = busqueda_lineal(lista, documento)
    if nodo is not None:
        print("Ya existe un cliente con ese documento.")
        return
    cliente = {"documento": documento,
               "nombre": leer_texto("Nombre: "),
               "apellidos": leer_texto("Apellidos: "),
               "ciudad": leer_texto("Ciudad: "),
               "telefono": leer_texto("Telefono: ")}
    tipo = leer_tipo_cuenta()
    saldo = leer_entero("Saldo inicial: ")

    bd.agregar_cliente(conexion, cliente)
    lista.insertar(cliente)
    numero = bd.agregar_cuenta(conexion, documento, tipo, saldo)
    print(f"Cliente agregado con la cuenta {numero}.")


def eliminar_cliente(conexion, lista):
    nodo = pedir_nodo(lista)
    if nodo is None:
        return
    mostrar_datos(conexion, nodo.cliente)
    if confirmar("Seguro que desea eliminar este cliente y sus cuentas?"):
        bd.eliminar_cliente(conexion, nodo.cliente["documento"])
        lista.eliminar(nodo)
        print("Cliente eliminado.")
    else:
        print("No se elimino nada.")


def agregar_cuenta(conexion, lista):
    nodo = pedir_nodo(lista)
    if nodo is None:
        return
    tipo = leer_tipo_cuenta()
    saldo = leer_entero("Saldo inicial: ")
    numero = bd.agregar_cuenta(conexion, nodo.cliente["documento"], tipo, saldo)
    print(f"Cuenta {numero} creada.")


def eliminar_cuenta(conexion):
    cuenta = pedir_cuenta(conexion)
    if cuenta is None:
        return
    print(f"  Cuenta {cuenta['numero']} {cuenta['tipo']} ${cuenta['saldo']:,}")
    if confirmar("Seguro que desea eliminar esta cuenta?"):
        bd.eliminar_cuenta(conexion, cuenta["numero"])
        print("Cuenta eliminada.")
    else:
        print("No se elimino nada.")


def depositar_o_retirar(conexion):
    cuenta = pedir_cuenta(conexion)
    if cuenta is None:
        return
    print(f"  Saldo actual: ${cuenta['saldo']:,}")
    opcion = ""
    while opcion not in ("1", "2"):
        opcion = input("1 = depositar, 2 = retirar: ").strip()
    tipo = "DEPOSITO" if opcion == "1" else "RETIRO"
    valor = leer_entero("Valor: ", 1)
    saldo = bd.registrar_movimiento(conexion, cuenta, tipo, valor)
    if saldo is None:
        print("Saldo insuficiente, no se hizo el retiro.")
    else:
        print(f"Listo. Saldo nuevo: ${saldo:,}")


def ver_movimientos(conexion):
    cuenta = pedir_cuenta(conexion)
    if cuenta is None:
        return
    movimientos = bd.obtener_movimientos(conexion, cuenta["numero"])
    if not movimientos:
        print("La cuenta no tiene movimientos.")
    for fecha, tipo, valor in movimientos:
        print(f"  {fecha}  {tipo:<8} ${valor:,}")


def probar_lineal(conexion, lista):
    documento = leer_entero("Documento a buscar: ")
    nodo, pasos = busqueda_lineal(lista, documento)
    if nodo is None:
        print("No se encontro.")
    else:
        mostrar_datos(conexion, nodo.cliente)
    print(f"Pasos: {pasos}  (peor caso con n = {lista.tamano}: {lista.tamano})")


def probar_binaria(conexion, lista):
    # La busqueda binaria necesita los datos ordenados
    clientes, _ = merge_sort(lista.recorrer_adelante(), clave_documento)
    documentos = [cliente["documento"] for cliente in clientes]
    n = len(documentos)

    documento = leer_entero("Documento a buscar: ")
    posicion, pasos = busqueda_binaria(documentos, documento)
    if posicion == -1:
        print("No se encontro.")
    else:
        print("Posicion en el arreglo ordenado:", posicion)
        mostrar_datos(conexion, clientes[posicion])
    # n.bit_length() es lo mismo que piso(log2 n) + 1
    print(f"Pasos: {pasos}  (peor caso con n = {n}: {n.bit_length()})")


def ordenar_clientes(lista):
    ordenados, comparaciones = merge_sort(lista.recorrer_adelante(),
                                          clave_nombre)
    mostrar_clientes(ordenados)
    ruta = os.path.join(CARPETA_SALIDA, "clientes_ordenados.csv")
    exportar_csv(ruta, ordenados, ["documento", "apellidos", "nombre",
                                   "ciudad", "telefono"])
    print("Comparaciones:", comparaciones)
    print("Archivo creado: salida/clientes_ordenados.csv")


def ordenar_cuentas(conexion):
    ordenadas, comparaciones = merge_sort(bd.obtener_cuentas(conexion),
                                          clave_saldo)
    for c in ordenadas:
        print(f"  {c['numero']}  {c['tipo']:<9} ${c['saldo']:>12,}")
    ruta = os.path.join(CARPETA_SALIDA, "cuentas_por_saldo.csv")
    exportar_csv(ruta, ordenadas, ["numero", "documento", "tipo", "saldo"])
    print("Comparaciones:", comparaciones)
    print("Archivo creado: salida/cuentas_por_saldo.csv")


def comparar_pasos():
    print("Midiendo, puede tardar unos segundos...")
    filas = comparacion.comparar()
    comparacion.mostrar(filas)
    ruta = os.path.join(CARPETA_SALIDA, "comparacion_pasos.csv")
    exportar_csv(ruta, filas, comparacion.COLUMNAS)
    print("Archivo creado: salida/comparacion_pasos.csv")


def main():
    os.makedirs(CARPETA_SALIDA, exist_ok=True)
    if not os.path.exists(RUTA_BD):
        print("No hay base de datos, se va a crear una.")
        crear_bd()

    conexion = bd.conectar(RUTA_BD)
    lista = cargar_lista(conexion)
    print(f"Se cargaron {lista.tamano} clientes en la lista doble.")

    while True:
        print(MENU)
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            mostrar_clientes(lista.recorrer_adelante())
        elif opcion == "2":
            mostrar_clientes(lista.recorrer_atras())
        elif opcion == "3":
            consultar_cliente(conexion, lista)
        elif opcion == "4":
            agregar_cliente(conexion, lista)
        elif opcion == "5":
            eliminar_cliente(conexion, lista)
        elif opcion == "6":
            agregar_cuenta(conexion, lista)
        elif opcion == "7":
            eliminar_cuenta(conexion)
        elif opcion == "8":
            depositar_o_retirar(conexion)
        elif opcion == "9":
            ver_movimientos(conexion)
        elif opcion == "10":
            probar_lineal(conexion, lista)
        elif opcion == "11":
            probar_binaria(conexion, lista)
        elif opcion == "12":
            ordenar_clientes(lista)
        elif opcion == "13":
            ordenar_cuentas(conexion)
        elif opcion == "14":
            comparar_pasos()
        elif opcion == "15":
            if confirmar("Se borran los cambios hechos. Continuar?"):
                conexion.close()
                crear_bd()
                conexion = bd.conectar(RUTA_BD)
                lista = cargar_lista(conexion)
                print(f"Listo, hay {lista.tamano} clientes.")
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")

    conexion.close()
    print("Hasta luego.")


if __name__ == "__main__":
    main()
