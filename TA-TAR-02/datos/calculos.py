"""Reproduce la tabulación Kano, la votación ponderada y la correlación de Spearman.

Uso (desde la carpeta TA-TAR-02):  python datos/calculos.py
Requiere Python 3.8 o superior, sin bibliotecas externas.
"""
import csv
from collections import Counter
from pathlib import Path

DATOS = Path(__file__).parent
IDS = [f"RF-{i:02d}" for i in range(1, 13)] + [f"RC-{i:02d}" for i in range(1, 9)]
RESPUESTAS = ["Me gusta", "Lo espero", "Me da igual", "Lo tolero", "No me gusta"]
# Filas: respuesta funcional. Columnas: respuesta disfuncional.
TABLA_KANO = ["QAAAO", "RIIIM", "RIIIM", "RIIIM", "RRRRQ"]
DESEMPATE = "MOAIRQ"


def leer(nombre):
    with open(DATOS / nombre, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def rangos_promedio(valores):
    """Rango 1 para el valor más alto, con rango promedio en los empates."""
    orden = sorted(valores, reverse=True)
    return [orden.index(v) + (orden.count(v) + 1) / 2 for v in valores]


def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    cov = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sx = sum((a - mx) ** 2 for a in x) ** 0.5
    sy = sum((b - my) ** 2 for b in y) ** 0.5
    return cov / (sx * sy)


# 1. Kano: las columnas 5 en adelante son pares (funcional, disfuncional)
kano = leer("respuestas_Kano.csv")[1:]
print(f"KANO ({len(kano)} personas)")
for f in range(8):
    conteo = Counter(
        TABLA_KANO[RESPUESTAS.index(p[4 + 2 * f])][RESPUESTAS.index(p[5 + 2 * f])]
        for p in kano
    )
    categoria = max(DESEMPATE, key=lambda c: conteo[c])
    detalle = " ".join(f"{c}={conteo[c]}" for c in "AOMIRQ")
    print(f"F{f + 1}: {detalle} -> {categoria}")

# 2. Votación: las columnas 4 a 23 son R01 a R20
votos = leer("respuestas_Votacion_Ponderada.csv")[1:]
for p in votos:
    suma = sum(int(v) for v in p[3:23])
    assert suma == 100, f"{p[1]} suma {suma} y debe sumar 100"
totales = [sum(int(p[3 + i]) for p in votos) for i in range(20)]
rv = rangos_promedio(totales)
print(f"\nVOTACIÓN ({len(votos)} personas)")
for rid, total, rango in zip(IDS, totales, rv):
    print(f"{rid}: total={total} orden={rango:g}")

# 3. Spearman entre MoSCoW y votación
filas = leer("resultados_moscow.csv")
cab = filas[0]
moscow = {f[0]: f for f in filas[1:]}
peso = {"Must": 4, "Should": 3, "Could": 2, "Won't": 1}
rm = rangos_promedio([peso[moscow[r][cab.index("moscow")]] for r in IDS])
rho = pearson(rm, rv)
d2 = sum((a - b) ** 2 for a, b in zip(rm, rv))
print(f"\nSpearman con rangos promedio: rho = {rho:.4f}")
print(f"Fórmula sin corrección por empates: {1 - 6 * d2 / (20 * (20 ** 2 - 1)):.4f}")
