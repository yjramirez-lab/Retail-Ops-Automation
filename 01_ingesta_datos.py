import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# 1. Configuración de la conexión segura
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "postgres")

# Engine usando credenciales seguras
engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

# 2. Cargar datos del CSV generado previamente
df = pd.read_csv('ventas_masivas_dirty.csv')

# --- LIMPIEZA INICIAL EN PYTHON ---
# Pasamos las ciudades a Mayúsculas y quitamos espacios en blanco
df['ciudad'] = df['ciudad'].str.upper().str.strip()
# ----------------------------------

# 3. Envío a SQL
try:
    df.to_sql('ventas_raw', engine, if_exists='append', index=False)
    print("🚀 ¡Datos inyectados con éxito en la tabla ventas_raw!")
except Exception as e:
    print(f"❌ Error al inyectar: {e}")