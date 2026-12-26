"""Pruebas del proyecto. Se ejecutan con:  python pruebas.py

Usan una base de datos temporal, asi que no cambian banco.db.
"""
import os
import random
import tempfile
import unittest

import base_datos as bd
from busquedas import busqueda_binaria, busqueda_lineal
from db.crear_bd import crear_bd
from lista_doble import ListaDoble
from merge_sort import clave_nombre, merge_sort


def crear_lista(documentos):
    lista = ListaDoble()
    for documento in documentos:
        lista.insertar({"documento": documento})
    return lista


def ver(clientes):
    return [cliente["documento"] for cliente in clientes]


class PruebasLista(unittest.TestCase):
    def test_recorridos(self):
        lista = crear_lista([3, 1, 2])
        self.assertEqual(ver(lista.recorrer_adelante()), [3, 1, 2])
        self.assertEqual(ver(lista.recorrer_atras()), [2, 1, 3])

    def test_eliminar_cabeza_medio_y_cola(self):
        for borrado, quedan in [(1, [2, 3]), (2, [1, 3]), (3, [1, 2])]:
            lista = crear_lista([1, 2, 3])
            lista.eliminar(busqueda_lineal(lista, borrado)[0])
            self.assertEqual(ver(lista.recorrer_adelante()), quedan)
            self.assertEqual(ver(lista.recorrer_atras()), quedan[::-1])
            self.assertEqual(lista.tamano, 2)

    def test_eliminar_el_unico_y_volver_a_insertar(self):
        lista = crear_lista([1])
        lista.eliminar(lista.cabeza)
        self.assertIsNone(lista.cabeza)
        self.assertIsNone(lista.cola)
        lista.insertar({"documento": 5})
        self.assertEqual(ver(lista.recorrer_atras()), [5])


class PruebasBusquedas(unittest.TestCase):
    def test_lineal(self):
        lista = crear_lista([10, 20, 30])
        self.assertEqual(busqueda_lineal(lista, 10)[1], 1)
        self.assertEqual(busqueda_lineal(lista, 30)[1], 3)
        self.assertEqual(busqueda_lineal(lista, 99), (None, 3))

    def test_binaria(self):
        for n in range(0, 130):
            arreglo = list(range(0, 2 * n, 2))
            for i in range(n):
                posicion, pasos = busqueda_binaria(arreglo, arreglo[i])
                self.assertEqual(posicion, i)
                self.assertLessEqual(pasos, n.bit_length())
            # Los impares no estan
            self.assertEqual(busqueda_binaria(arreglo, n * 2 + 1)[0], -1)


class PruebasMergeSort(unittest.TestCase):
    def test_contra_sorted(self):
        # Aqui sorted solo se usa para revisar el resultado
        azar = random.Random(7)
        for n in range(0, 100):
            datos = [azar.randint(0, 50) for i in range(n)]
            copia = datos[:]
            self.assertEqual(merge_sort(datos, lambda x: x)[0], sorted(datos))
            self.assertEqual(datos, copia)

    def test_es_estable(self):
        datos = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]
        ordenado, _ = merge_sort(datos, lambda x: x[0])
        self.assertEqual(ordenado, [(1, "b"), (1, "d"), (2, "a"), (2, "c")])

    def test_tildes(self):
        clientes = []
        for apellido in ["Zapata", "Núñez", "Nuzco", "Álvarez", "Bermúdez"]:
            clientes.append({"apellidos": apellido, "nombre": "Ana"})
        ordenados, _ = merge_sort(clientes, clave_nombre)
        self.assertEqual([c["apellidos"] for c in ordenados],
                         ["Álvarez", "Bermúdez", "Núñez", "Nuzco", "Zapata"])


class PruebasBaseDatos(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        ruta = os.path.join(self.carpeta.name, "prueba.db")
        crear_bd(ruta)
        self.conexion = bd.conectar(ruta)

    def tearDown(self):
        self.conexion.close()
        self.carpeta.cleanup()

    def test_datos_iniciales(self):
        self.assertGreaterEqual(len(bd.obtener_clientes(self.conexion)), 50)
        tipos = {c["tipo"] for c in bd.obtener_cuentas(self.conexion)}
        self.assertEqual(tipos, {"AHORROS", "CORRIENTE"})

    def test_eliminar_cliente_borra_sus_cuentas(self):
        documento = bd.obtener_clientes(self.conexion)[0]["documento"]
        self.assertTrue(bd.cuentas_de_cliente(self.conexion, documento))
        bd.eliminar_cliente(self.conexion, documento)
        self.assertEqual(bd.cuentas_de_cliente(self.conexion, documento), [])

    def test_deposito_y_retiro(self):
        cuenta = bd.obtener_cuentas(self.conexion)[0]
        saldo = cuenta["saldo"]
        self.assertEqual(bd.registrar_movimiento(
            self.conexion, cuenta, "DEPOSITO", 500), saldo + 500)
        self.assertIsNone(bd.registrar_movimiento(
            self.conexion, cuenta, "RETIRO", saldo + 1000))
        self.assertEqual(len(bd.obtener_movimientos(
            self.conexion, cuenta["numero"])), 1)


if __name__ == "__main__":
    unittest.main()
