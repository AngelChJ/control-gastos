#!/usr/bin/env python3
"""Valida gastos.csv y genera datos.json para la página web.

Uso:
    python procesar_gastos.py                    # lee gastos.csv y escribe datos.json
    python procesar_gastos.py entrada.csv salida.json
"""

import csv
import json
import math
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

CATEGORIAS_VALIDAS = {"comida", "transporte", "hogar", "salud", "ocio", "otros"}


def validar_fila(fila, numero):
    """Valida una fila del CSV. Devuelve (registro, error); solo uno es None."""
    try:
        fecha = datetime.strptime(fila["fecha"].strip(), "%Y-%m-%d").date()
    except (KeyError, AttributeError, ValueError):
        return None, f"línea {numero}: fecha inválida (usa AAAA-MM-DD)"

    try:
        monto = float(fila["monto"])
    except (KeyError, TypeError, ValueError):
        return None, f"línea {numero}: monto inválido"
    if not math.isfinite(monto) or monto <= 0:
        return None, f"línea {numero}: el monto debe ser un número mayor que cero"

    categoria = (fila.get("categoria") or "").strip().lower()
    if categoria not in CATEGORIAS_VALIDAS:
        return None, f"línea {numero}: categoría '{categoria}' no válida"

    registro = {
        "fecha": fecha.isoformat(),
        "monto": round(monto, 2),
        "categoria": categoria,
        "descripcion": (fila.get("descripcion") or "").strip(),
    }
    return registro, None


def leer_gastos(ruta):
    """Lee el CSV. Devuelve (registros válidos, lista de errores)."""
    registros, errores = [], []
    with open(ruta, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        # La línea 1 del archivo es el encabezado, por eso empezamos en 2.
        for numero, fila in enumerate(lector, start=2):
            registro, error = validar_fila(fila, numero)
            if error:
                errores.append(error)
            else:
                registros.append(registro)
    return registros, errores


def resumir(registros):
    """Calcula el total general y el total por mes (AAAA-MM)."""
    por_mes = defaultdict(float)
    for registro in registros:
        por_mes[registro["fecha"][:7]] += registro["monto"]
    return {
        "total": round(sum(r["monto"] for r in registros), 2),
        "por_mes": {mes: round(total, 2) for mes, total in sorted(por_mes.items())},
    }


def main(argv):
    entrada = Path(argv[1]) if len(argv) > 1 else Path("gastos.csv")
    salida = Path(argv[2]) if len(argv) > 2 else Path("datos.json")

    if not entrada.exists():
        print(f"No encontré el archivo {entrada}", file=sys.stderr)
        return 1

    registros, errores = leer_gastos(entrada)
    for error in errores:
        print("Aviso:", error, file=sys.stderr)

    registros.sort(key=lambda r: r["fecha"], reverse=True)
    datos = {"resumen": resumir(registros), "registros": registros}
    salida.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"{len(registros)} gastos válidos, {len(errores)} filas con error -> {salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
