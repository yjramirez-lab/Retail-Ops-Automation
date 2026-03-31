import os
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from dotenv import load_dotenv

load_dotenv()

# 1. Configuración de la página
st.set_page_config(page_title="Dashboard Retail 2026", layout="wide")

st.title("📊 Análisis Estratégico de Ventas - Proyecto Retail")
st.markdown("Esta aplicación web consume datos transaccionales en tiempo real.")

# 2. Conexión a la Base de Datos segura e híbrida
USE_SQLITE = os.getenv("USE_SQLITE", "true").lower() == "true"

if USE_SQLITE:
    engine = create_engine('sqlite:///retail.db')
else:
    url_object = URL.create(
        drivername="postgresql",
        username=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASS", ""),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 5432)),
        database=os.getenv("DB_NAME", "postgres")
    )
    engine = create_engine(url_object)

# 3. Extracción de Datos (Cambiamos la fuente a la tabla completa)
@st.cache_data 
def cargar_datos():
    # En lugar de la Vista, usamos la tabla que sí tiene la columna 'fecha'
    query = "SELECT * FROM ventas_clean" 
    return pd.read_sql(query, engine)

# ... (mantén las importaciones y la conexión igual)

df = cargar_datos()

# --- NUEVA SECCIÓN: BARRA LATERAL ---
st.sidebar.header("Filtros de Análisis")
ciudad_seleccionada = st.sidebar.multiselect(
    "Selecciona una o varias ciudades:",
    options=df["ciudad"].unique(),
    default=df["ciudad"].unique()
)

# Filtramos el DataFrame según la selección
df_filtrado = df[df["ciudad"].isin(ciudad_seleccionada)]
# ... (debajo de donde defines df_filtrado)

st.subheader("📈 Evolución de Ventas Mensuales")

# --- PROCESAMIENTO DE TIEMPO ---
# 1. Aseguramos que la fecha sea tipo datetime
df_filtrado['fecha'] = pd.to_datetime(df_filtrado['fecha'])

# 2. Agrupamos por mes usando el nombre real de la columna: 'total_venta'
df_mensual = df_filtrado.resample('M', on='fecha')['total_venta'].sum().reset_index()

# --- VISUALIZACIÓN ---
st.subheader("📈 Evolución de Ventas Mensuales")
st.line_chart(data=df_mensual, x="fecha", y="total_venta")

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.subheader("Ingresos por Ciudad")
    st.bar_chart(data=df_filtrado, x="ciudad", y="total_venta")
with col2:
    st.subheader("Distribución por Categoría")
    df_cat = df_filtrado.groupby("categoria")["total_venta"].sum().reset_index()
    st.bar_chart(data=df_cat, x="categoria", y="total_venta")

# Actualizamos también la métrica de la barra lateral
total_ingresos = df_filtrado["total_venta"].sum()
st.sidebar.metric("Total Ventas (5k filas)", f"${total_ingresos:,.0f}")