"""Crea db/banco.db con el esquema y 60 clientes de prueba (inventados).

Se puede ejecutar solo:  python db/crear_bd.py
"""
import os
import random
import sqlite3

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_BD = os.path.join(CARPETA, "banco.db")
RUTA_ESQUEMA = os.path.join(CARPETA, "sql", "esquema.sql")

TOTAL_CLIENTES = 60

NOMBRES = ["Ana", "Carlos", "Diana", "Andrés", "Laura", "Jorge", "Camila",
           "Felipe", "Valentina", "Santiago", "Paola", "Miguel", "Sofía",
           "Julián", "Natalia", "Óscar", "Daniela", "Iván", "Marcela", "Luis"]
APELLIDOS = ["Álvarez", "Bermúdez", "Castro", "Díaz", "Escobar", "Franco",
             "García", "Hurtado", "Jiménez", "López", "Muñoz", "Núñez",
             "Ortiz", "Perea", "Quintero", "Rojas", "Suárez", "Torres",
             "Vargas", "Zapata"]
CIUDADES = ["Cali", "Palmira", "Buga", "Tuluá", "Jamundí", "Yumbo"]


def crear_bd(ruta=RUTA_BD):
    # Con la misma semilla siempre salen los mismos datos
    azar = random.Random(2026)

    conexion = sqlite3.connect(ruta)
    with open(RUTA_ESQUEMA, encoding="utf-8") as archivo:
        conexion.executescript(archivo.read())

    # sample no repite valores, asi no hay documentos duplicados
    documentos = azar.sample(range(10000000, 99999999), TOTAL_CLIENTES)
    numero_cuenta = 50001

    for documento in documentos:
        nombre = azar.choice(NOMBRES)
        apellidos = azar.choice(APELLIDOS) + " " + azar.choice(APELLIDOS)
        ciudad = azar.choice(CIUDADES)
        telefono = "300" + str(azar.randint(1000000, 9999999))
        conexion.execute("INSERT INTO clientes VALUES (?, ?, ?, ?, ?)",
                         (documento, nombre, apellidos, ciudad, telefono))

        # Cada cliente tiene una cuenta y algunos tienen las dos
        tipos = azar.choice([["AHORROS"], ["CORRIENTE"],
                             ["AHORROS", "CORRIENTE"]])
        for tipo in tipos:
            saldo = azar.randint(10, 5000) * 1000
            conexion.execute("INSERT INTO cuentas VALUES (?, ?, ?, ?)",
                             (numero_cuenta, documento, tipo, saldo))
            numero_cuenta += 1

    conexion.commit()
    conexion.close()


if __name__ == "__main__":
    crear_bd()
    print("Base de datos creada en", RUTA_BD)
