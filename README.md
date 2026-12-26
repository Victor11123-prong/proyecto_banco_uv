# Banco UV

Proyecto final de Análisis y Diseño de Algoritmos (ADA), Universidad del Valle.

Es un banco educativo de consola con SQLite y una lista doblemente enlazada de
clientes. Tiene búsqueda lineal y binaria, un Merge Sort propio que exporta a
CSV y una comparación de los pasos medidos con la teoría.

**Integrantes:** _(escribir nombres y códigos)_

## Requisitos

Python 3.8 o superior. No hay que instalar librerías.

## Cómo ejecutarlo

Abra una terminal en la carpeta del proyecto.

**Windows**

```
python main.py
```

Si `python` no funciona, use `py main.py`.

**Mac**

```
python3 main.py
```

El repositorio ya trae `db/banco.db` con 60 clientes inventados. Si se borra, el
programa la vuelve a crear al iniciar. También se puede regenerar con la opción
15 del menú o con `python db/crear_bd.py` (en Mac, `python3`).

## Pruebas

```
python pruebas.py
```

Usan una base temporal, no cambian `banco.db`.

## Archivos

| Archivo | Contenido |
|---|---|
| `main.py` | Menú principal |
| `base_datos.py` | Consultas a SQLite (módulo A) |
| `lista_doble.py` | Nodos y operaciones de la lista (módulo B) |
| `busquedas.py` | Búsqueda lineal y binaria (módulo C) |
| `comparacion.py` | Pasos medidos contra n y log₂(n) (módulo C) |
| `merge_sort.py` | Merge Sort y exportación a CSV (módulo D) |
| `pruebas.py` | Pruebas automáticas |
| `db/crear_bd.py`, `db/sql/esquema.sql` | Esquema y datos iniciales |
| `salida/` | CSV que generan las opciones 12, 13 y 14 |
| `capturas/sesion_consola.txt` | Salida de una sesión completa |
| `informe.docx` | Informe (módulo E) |

## Ayuda externa

El código, las pruebas y el informe se elaboraron con Claude, el asistente de
inteligencia artificial de Anthropic, a partir del enunciado del curso.
