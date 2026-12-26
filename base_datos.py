"""Modulo A: consultas a la base de datos SQLite."""
import sqlite3
from datetime import datetime


def conectar(ruta):
    conexion = sqlite3.connect(ruta)
    # SQLite no revisa las llaves foraneas si no se activa esto
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


# ---------- clientes ----------

def obtener_clientes(conexion):
    filas = conexion.execute(
        "SELECT documento, nombre, apellidos, ciudad, telefono FROM clientes")
    clientes = []
    for fila in filas:
        clientes.append({"documento": fila[0], "nombre": fila[1],
                         "apellidos": fila[2], "ciudad": fila[3],
                         "telefono": fila[4]})
    return clientes


def agregar_cliente(conexion, cliente):
    conexion.execute("INSERT INTO clientes VALUES (?, ?, ?, ?, ?)",
                     (cliente["documento"], cliente["nombre"],
                      cliente["apellidos"], cliente["ciudad"],
                      cliente["telefono"]))
    conexion.commit()


def eliminar_cliente(conexion, documento):
    # Las cuentas se borran solas por el ON DELETE CASCADE
    conexion.execute("DELETE FROM clientes WHERE documento = ?", (documento,))
    conexion.commit()


# ---------- cuentas ----------

def convertir_cuentas(filas):
    cuentas = []
    for fila in filas:
        cuentas.append({"numero": fila[0], "documento": fila[1],
                        "tipo": fila[2], "saldo": fila[3]})
    return cuentas


def obtener_cuentas(conexion):
    return convertir_cuentas(conexion.execute(
        "SELECT numero, documento, tipo, saldo FROM cuentas"))


def cuentas_de_cliente(conexion, documento):
    return convertir_cuentas(conexion.execute(
        "SELECT numero, documento, tipo, saldo FROM cuentas "
        "WHERE documento = ?", (documento,)))


def agregar_cuenta(conexion, documento, tipo, saldo):
    """Crea la cuenta y devuelve el numero que le toco."""
    mayor = conexion.execute("SELECT MAX(numero) FROM cuentas").fetchone()[0]
    if mayor is None:
        mayor = 50000
    numero = mayor + 1
    conexion.execute("INSERT INTO cuentas VALUES (?, ?, ?, ?)",
                     (numero, documento, tipo, saldo))
    conexion.commit()
    return numero


def eliminar_cuenta(conexion, numero):
    conexion.execute("DELETE FROM cuentas WHERE numero = ?", (numero,))
    conexion.commit()


# ---------- depositos y retiros (opcional) ----------

def registrar_movimiento(conexion, cuenta, tipo, valor):
    """Cambia el saldo y guarda el movimiento. Devuelve el saldo nuevo,
    o None si es un retiro y no alcanza el saldo."""
    if tipo == "RETIRO":
        if valor > cuenta["saldo"]:
            return None
        saldo_nuevo = cuenta["saldo"] - valor
    else:
        saldo_nuevo = cuenta["saldo"] + valor

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conexion.execute("UPDATE cuentas SET saldo = ? WHERE numero = ?",
                     (saldo_nuevo, cuenta["numero"]))
    conexion.execute("INSERT INTO movimientos (numero, tipo, valor, fecha) "
                     "VALUES (?, ?, ?, ?)",
                     (cuenta["numero"], tipo, valor, fecha))
    conexion.commit()
    return saldo_nuevo


def obtener_movimientos(conexion, numero):
    return conexion.execute(
        "SELECT fecha, tipo, valor FROM movimientos "
        "WHERE numero = ? ORDER BY id", (numero,)).fetchall()
