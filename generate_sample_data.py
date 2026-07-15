"""Genera sample_sales_data.csv: datos sintéticos de ventas para practicar EDA."""
import random
from datetime import datetime, timedelta
import csv

random.seed(7)

PRODUCTOS = [
    ("Camiseta básica", "Ropa", 35000),
    ("Jean clásico", "Ropa", 89000),
    ("Tenis running", "Calzado", 145000),
    ("Sandalias", "Calzado", 62000),
    ("Mochila urbana", "Accesorios", 78000),
    ("Gorra", "Accesorios", 28000),
    ("Chaqueta impermeable", "Ropa", 168000),
    ("Medias pack x3", "Accesorios", 18000),
]
CIUDADES = ["Medellín", "Bogotá", "Cali", "Barranquilla", "Turbo"]
CANALES = ["tienda_fisica", "online", "online", "marketplace"]

rows = []
start = datetime(2025, 8, 1)
for i in range(3000):
    fecha = start + timedelta(days=random.randint(0, 330))
    producto, categoria, precio_base = random.choice(PRODUCTOS)
    cantidad = random.choices([1, 2, 3, 4], weights=[60, 25, 10, 5])[0]
    descuento_pct = random.choices([0, 10, 20, 30], weights=[65, 15, 12, 8])[0]
    precio_unitario = round(precio_base * (1 - descuento_pct / 100))
    ciudad = random.choice(CIUDADES)
    canal = random.choice(CANALES)
    rows.append([
        fecha.strftime("%Y-%m-%d"), producto, categoria, cantidad,
        precio_unitario, descuento_pct, ciudad, canal
    ])

with open("sample_sales_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["fecha", "producto", "categoria", "cantidad",
                      "precio_unitario", "descuento_pct", "ciudad", "canal"])
    writer.writerows(rows)

print(f"Generadas {len(rows)} filas en sample_sales_data.csv")
