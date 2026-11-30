import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
fechas = pd.date_range("2025-11-01", "2026-10-31")

productos = [
    ("Café americano", "Bebidas", 35, 9, 40),
    ("Latte", "Bebidas", 55, 15, 28),
    ("Frappé", "Bebidas", 65, 20, 18),
    ("Té chai", "Bebidas", 50, 12, 10),
    ("Pan dulce", "Panadería", 22, 8, 35),
    ("Croissant", "Panadería", 38, 14, 16),
    ("Baguette de jamón", "Alimentos", 85, 38, 12),
    ("Ensalada", "Alimentos", 95, 42, 6),
]

filas = []
for f in fechas:
    factor = 1.35 if f.day_of_week >= 5 else 1.0
    if f.month in (6, 7):
        factor *= 1.15
    for nombre, cat, precio, costo, base in productos:
        u = int(rng.poisson(base * factor))
        if u > 0:
            filas.append((f.date(), nombre, cat, u, precio, costo))

df = pd.DataFrame(filas, columns=["fecha", "producto", "categoria", "unidades", "precio", "costo"])
df["venta"] = df["unidades"] * df["precio"]
df["utilidad"] = df["unidades"] * (df["precio"] - df["costo"])
df.to_csv("data/ventas_demo.csv", index=False, encoding="utf-8")

print("Filas:", len(df))
print("Rango:", df["fecha"].min(), "a", df["fecha"].max())
print("Venta total:", round(df["venta"].sum(), 2), "| Utilidad total:", round(df["utilidad"].sum(), 2))
print(df.groupby("categoria")[["venta", "utilidad"]].sum().round(0))

