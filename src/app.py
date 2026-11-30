import io

import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Reporte de ventas", layout="wide")

DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]


@st.cache_data
def cargar():
    df = pd.read_csv("data/ventas_demo.csv", parse_dates=["fecha"])
    df["mes"] = df["fecha"].dt.to_period("M").astype(str)
    df["dia_semana"] = df["fecha"].dt.day_of_week.map(lambda i: DIAS[i])
    return df


def a_excel(datos):
    mensual = datos.groupby("mes")[["unidades", "venta", "utilidad"]].sum().reset_index()
    producto = (
        datos.groupby(["categoria", "producto"])[["unidades", "venta", "utilidad"]]
        .sum()
        .reset_index()
        .sort_values("utilidad", ascending=False)
    )
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as w:
        mensual.to_excel(w, sheet_name="Resumen mensual", index=False)
        producto.to_excel(w, sheet_name="Por producto", index=False)
        datos.drop(columns=["mes", "dia_semana"]).to_excel(w, sheet_name="Datos", index=False)
    return buffer.getvalue()


df = cargar()

st.title("Reporte de ventas: cafetería (datos de demostración)")
st.caption("Datos simulados con semilla fija para fines de portafolio. Utilidad bruta = precio menos costo de insumos.")

categorias = sorted(df["categoria"].unique())
sel_cat = st.sidebar.multiselect("Categorías", categorias, default=categorias)
f_min, f_max = df["fecha"].min().date(), df["fecha"].max().date()
rango = st.sidebar.date_input("Periodo", value=(f_min, f_max), min_value=f_min, max_value=f_max)

if len(rango) != 2:
    st.info("Elige una fecha de inicio y una de fin.")
    st.stop()

datos = df[
    df["categoria"].isin(sel_cat)
    & df["fecha"].between(pd.Timestamp(rango[0]), pd.Timestamp(rango[1]))
]
if datos.empty:
    st.warning("No hay datos con esos filtros.")
    st.stop()

venta = datos["venta"].sum()
utilidad = datos["utilidad"].sum()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Ventas", f"${venta:,.0f}")
c2.metric("Utilidad bruta", f"${utilidad:,.0f}")
c3.metric("Margen bruto", f"{utilidad / venta * 100:.1f} %")
c4.metric("Unidades vendidas", f"{datos['unidades'].sum():,}")

st.subheader("Ventas por mes")
mensual = datos.groupby("mes")[["venta", "utilidad"]].sum().reset_index().melt("mes", var_name="medida", value_name="monto")
st.altair_chart(
    alt.Chart(mensual).mark_bar().encode(
        x=alt.X("mes:N", title="Mes"),
        y=alt.Y("monto:Q", title="Pesos"),
        xOffset="medida:N",
        color=alt.Color("medida:N", title="Medida", scale=alt.Scale(scheme="category10")),
        tooltip=["mes", "medida", alt.Tooltip("monto:Q", format=",.0f")],
    ).properties(height=350),
    width="stretch",
)

izq, der = st.columns(2)
with izq:
    st.subheader("Utilidad por producto")
    prod = datos.groupby("producto")["utilidad"].sum().reset_index().sort_values("utilidad", ascending=False)
    st.altair_chart(
        alt.Chart(prod).mark_bar().encode(
            x=alt.X("utilidad:Q", title="Utilidad bruta"),
            y=alt.Y("producto:N", sort="-x", title=None),
            tooltip=["producto", alt.Tooltip("utilidad:Q", format=",.0f")],
        ).properties(height=320),
        width="stretch",
    )
with der:
    st.subheader("Ventas promedio por día de la semana")
    por_dia = datos.groupby(["fecha", "dia_semana"])["venta"].sum().reset_index()
    por_dia = por_dia.groupby("dia_semana")["venta"].mean().reset_index()
    st.altair_chart(
        alt.Chart(por_dia).mark_bar().encode(
            x=alt.X("dia_semana:N", sort=DIAS, title=None),
            y=alt.Y("venta:Q", title="Venta diaria promedio"),
            tooltip=["dia_semana", alt.Tooltip("venta:Q", format=",.0f")],
        ).properties(height=320),
        width="stretch",
    )

st.download_button(
    "Descargar reporte en Excel",
    data=a_excel(datos),
    file_name="reporte_ventas.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)
