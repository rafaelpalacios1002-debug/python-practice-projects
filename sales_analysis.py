"""
Análisis exploratorio de datos de ventas con pandas.

Lee sample_sales_data.csv, calcula KPIs de negocio (ingresos, ticket
promedio, top productos/ciudades, tendencia mensual) y genera:
  - summary_report.txt  (resumen en texto)
  - monthly_revenue.png (gráfico de ingresos por mes)

Uso:
    python sales_analysis.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # sin GUI, solo guardar a archivo
import matplotlib.pyplot as plt


def cargar_datos(path: str = "sample_sales_data.csv") -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["fecha"])
    df["ingreso"] = df["cantidad"] * df["precio_unitario"]
    df["mes"] = df["fecha"].dt.to_period("M").astype(str)
    return df


def resumen_general(df: pd.DataFrame) -> dict:
    return {
        "filas": len(df),
        "rango_fechas": (df["fecha"].min().date(), df["fecha"].max().date()),
        "ingresos_totales": df["ingreso"].sum(),
        "ticket_promedio": df.groupby(df["fecha"].dt.date)["ingreso"].sum().mean(),
        "unidades_vendidas": df["cantidad"].sum(),
    }


def top_productos(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return (
        df.groupby("producto")
        .agg(ingresos=("ingreso", "sum"), unidades=("cantidad", "sum"))
        .sort_values("ingresos", ascending=False)
        .head(n)
    )


def ventas_por_ciudad(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("ciudad")["ingreso"]
        .sum()
        .sort_values(ascending=False)
        .to_frame("ingresos")
    )


def ventas_por_canal(df: pd.DataFrame) -> pd.DataFrame:
    total = df["ingreso"].sum()
    out = df.groupby("canal")["ingreso"].sum().sort_values(ascending=False).to_frame("ingresos")
    out["pct_del_total"] = (out["ingresos"] / total * 100).round(1)
    return out


def ingresos_mensuales(df: pd.DataFrame) -> pd.Series:
    return df.groupby("mes")["ingreso"].sum().sort_index()


def graficar_tendencia_mensual(serie: pd.Series, out_path: str = "monthly_revenue.png"):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    serie.plot(kind="bar", ax=ax, color="#1F3864")
    ax.set_title("Ingresos por mes")
    ax.set_xlabel("Mes")
    ax.set_ylabel("Ingresos (COP)")
    ax.yaxis.set_major_formatter(lambda x, _: f"{x/1e6:.1f}M")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)


def main():
    df = cargar_datos()
    resumen = resumen_general(df)
    top5 = top_productos(df)
    ciudades = ventas_por_ciudad(df)
    canales = ventas_por_canal(df)
    mensual = ingresos_mensuales(df)

    graficar_tendencia_mensual(mensual)

    lines = []
    lines.append("=== RESUMEN DE VENTAS ===")
    lines.append(f"Filas analizadas: {resumen['filas']}")
    lines.append(f"Rango de fechas: {resumen['rango_fechas'][0]} a {resumen['rango_fechas'][1]}")
    lines.append(f"Ingresos totales: ${resumen['ingresos_totales']:,.0f} COP")
    lines.append(f"Unidades vendidas: {resumen['unidades_vendidas']:,}")
    lines.append(f"Ingreso promedio por día con ventas: ${resumen['ticket_promedio']:,.0f} COP")
    lines.append("")
    lines.append("=== TOP 5 PRODUCTOS POR INGRESOS ===")
    lines.append(top5.to_string())
    lines.append("")
    lines.append("=== VENTAS POR CIUDAD ===")
    lines.append(ciudades.to_string())
    lines.append("")
    lines.append("=== MIX DE INGRESOS POR CANAL ===")
    lines.append(canales.to_string())
    lines.append("")
    lines.append("=== INGRESOS POR MES ===")
    lines.append(mensual.to_string())

    report = "\n".join(lines)
    with open("summary_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print("\nArchivos generados: summary_report.txt, monthly_revenue.png")


if __name__ == "__main__":
    main()
