# 🐍 Python Practice Projects

Proyectos prácticos de Python enfocados en análisis de datos y automatización. Cada carpeta es independiente y ejecutable.

## 📁 Estructura

```
python-practice-projects/
├── data-analysis/
│   ├── generate_sample_data.py   # genera datos sintéticos de ventas
│   ├── sample_sales_data.csv     # dataset generado (3,000 filas)
│   ├── sales_analysis.py         # EDA con pandas: KPIs, top productos, tendencia mensual
│   ├── summary_report.txt        # output de ejemplo ya generado
│   └── monthly_revenue.png       # gráfico de ejemplo ya generado
├── automation/
│   ├── file_organizer.py         # organiza archivos de una carpeta por tipo/extensión
│   └── test_file_organizer.py    # 7 tests con pytest (100% de los casos cubiertos)
├── requirements.txt
└── README.md
```

## 1️⃣ Data Analysis — Análisis de ventas con pandas

Analiza un dataset sintético de 3,000 transacciones de venta (multi-ciudad, multi-canal) y calcula:

- Ingresos totales y unidades vendidas
- Top 5 productos por ingresos
- Ventas por ciudad y por canal (tienda física / online / marketplace)
- Tendencia de ingresos mes a mes (con gráfico)

```bash
cd data-analysis
pip install -r ../requirements.txt
python generate_sample_data.py   # opcional: regenera el dataset
python sales_analysis.py         # corre el análisis completo
```

**Resultado real de la última corrida** (ver `summary_report.txt` completo):
- 3,000 filas analizadas, rango ago-2025 a jun-2026
- Ingresos totales: **$351,152,200 COP**
- Producto top: **Chaqueta impermeable** ($98.9M COP en ingresos)
- Canal dominante: **online** (52.3% de los ingresos)

## 2️⃣ Automation — Organizador de archivos

Script de línea de comandos que ordena los archivos sueltos de una carpeta en subcarpetas por tipo (Documentos, Imágenes, Hojas de cálculo, Código, etc.), con modo `--dry-run` para simular sin mover nada.

```bash
cd automation
python file_organizer.py ~/Downloads --dry-run   # simula
python file_organizer.py ~/Downloads              # organiza de verdad
python -m pytest test_file_organizer.py -v        # correr los tests (7 casos)
```

## 🛠️ Tecnologías

- Python 3.10+
- pandas, matplotlib
- pytest (TDD para el script de automatización)
- pathlib, argparse, shutil (librería estándar)

## 📈 Próximos pasos

- [ ] Agregar un tercer mini-proyecto de scraping/APIs
- [ ] Empaquetar `file_organizer.py` como comando instalable (`pip install -e .`)
- [ ] Agregar type hints completos y `mypy` al pipeline

## 📄 Licencia

MIT
