-- Esquema del Banco UV

DROP TABLE IF EXISTS movimientos;
DROP TABLE IF EXISTS cuentas;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    documento INTEGER PRIMARY KEY,
    nombre    TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    ciudad    TEXT NOT NULL,
    telefono  TEXT NOT NULL
);

-- El saldo se guarda en pesos enteros para no tener errores de decimales
CREATE TABLE cuentas (
    numero    INTEGER PRIMARY KEY,
    documento INTEGER NOT NULL,
    tipo      TEXT NOT NULL CHECK (tipo IN ('AHORROS', 'CORRIENTE')),
    saldo     INTEGER NOT NULL DEFAULT 0 CHECK (saldo >= 0),
    FOREIGN KEY (documento) REFERENCES clientes (documento) ON DELETE CASCADE
);

-- Opcional: historial de depositos y retiros
CREATE TABLE movimientos (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    numero INTEGER NOT NULL,
    tipo   TEXT NOT NULL CHECK (tipo IN ('DEPOSITO', 'RETIRO')),
    valor  INTEGER NOT NULL CHECK (valor > 0),
    fecha  TEXT NOT NULL,
    FOREIGN KEY (numero) REFERENCES cuentas (numero) ON DELETE CASCADE
);
