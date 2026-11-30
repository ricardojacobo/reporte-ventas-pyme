# Reporte de ventas para PyMEs (demo)

Dashboard interactivo y reporte descargable en Excel para un negocio pequeño. Muestra cómo convertir las ventas diarias de un negocio en indicadores que el dueño puede revisar y compartir.

![Dashboard de ventas](docs/dashboard.png)

## Qué incluye

- Indicadores: ventas, utilidad bruta, margen bruto y unidades vendidas.
- Ventas y utilidad por mes, utilidad por producto y venta promedio por día de la semana.
- Filtros por categoría y por periodo.
- Botón para descargar un Excel con tres hojas (resumen mensual, por producto y datos). El archivo respeta los filtros activos.

## Datos

Los datos son **simulados**, no corresponden a un negocio real. Se generan con `src/generar_datos.py` y una semilla fija, así que cualquiera obtiene los mismos resultados.

- Cafetería ficticia con 8 productos en 3 categorías (Bebidas, Panadería, Alimentos).
- Del 2025-11-01 al 2026-10-31: 2,919 filas, $3,104,088 en ventas y $2,092,573 de utilidad bruta.
- La simulación sube las ventas 35 % en fin de semana y 15 % en junio y julio.
- Utilidad bruta = precio menos costo de insumos, sin renta, sueldos ni otros gastos.

## Cómo ejecutarlo (Windows, PowerShell)

    git clone https://github.com/ricardojacobo/reporte-ventas-pyme.git
    cd reporte-ventas-pyme
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python src\generar_datos.py
    streamlit run src\app.py

## Usarlo con datos reales

Reemplaza `data/ventas_demo.csv` por un archivo con las mismas columnas: `fecha, producto, categoria, unidades, precio, costo, venta, utilidad`.

## Stack

Python, pandas, Streamlit, Altair, openpyxl.
