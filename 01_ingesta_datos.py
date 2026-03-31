import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

# Conexión dual: SQLite (Portafolio Gratis) o PostgreSQL (Estándar Empresarial)
USE_SQLITE = os.getenv("USE_SQLITE", "true").lower() == "true"

if USE_SQLITE:
    print("Iniciando Ingesta en Modo SQLite (Stand-alone Portafolio)...")
    engine = create_engine('sqlite:///retail.db')
else:
    print("Iniciando Ingesta en Modo PostgreSQL (Producción)...")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASS = os.getenv("DB_PASS", "")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "postgres")
    engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

df = pd.read_csv('ventas_masivas_dirty.csv')

# --- 1. CAPA BRONZE (Datos Crudos) ---
df['ciudad'] = df['ciudad'].str.upper().str.strip()

try:
    df.to_sql('ventas_raw', engine, if_exists='replace', index=False)
except Exception as e:
    print(f"❌ Error al inyectar capa Bronze: {e}")

# --- 2. CAPA SILVER SIMULADA PARA SQLITE ---
# (Nota: En un entorno de Producción PostgreSQL, esto lo hace el script sql/02_limpieza_silver.sql)
df_clean = df.copy()
df_clean['fecha'] = pd.to_datetime(df_clean['fecha'], format='mixed', dayfirst=True).dt.strftime('%Y-%m-%d')
df_clean['cantidad'] = df_clean['cantidad'].astype(int)
df_clean['precio_unitario'] = df_clean['precio_unitario'].astype(str).str.replace('.', '').astype(float)
df_clean['total_venta'] = df_clean['total_venta'].astype(str).str.replace('.', '').astype(float)

try:
    df_clean.to_sql('ventas_clean', engine, if_exists='replace', index=False)
    print("🚀 ¡Base de Datos 'retail.db' generada y estructurada con éxito en Capa Silver!")
except Exception as e:
    print(f"❌ Error al inyectar capa Silver: {e}")