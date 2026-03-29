import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
from sqlalchemy.engine import URL  # <--- Herramienta profesional para manejar rutas

# 1. Configuramos los parámetros por separado
# (Esto es mucho más limpio para tu portafolio)
url_object = URL.create(
    drivername="postgresql",
    username="postgres",
    password="pekis099",  # Escribe tu contraseña REAL aquí (sin quote_plus)
    host="localhost",
    port=5432,
    database="postgres"
)

# Creamos el motor con codificación explícita para evitar líos con las tildes
engine = create_engine(url_object, client_encoding='utf8')

# 2. Extraer los datos de la tabla limpia que creamos en DBeaver
query = "SELECT categoria, SUM(total_venta) as total FROM ventas_clean GROUP BY categoria"

try:
    print("⏳ Conectando y extrayendo datos...")
    df = pd.read_sql(query, engine)
    
    if df.empty:
        print("⚠️ La tabla está vacía. ¿Hiciste el INSERT en DBeaver?")
    else:
        # 3. Crear el gráfico
        plt.figure(figsize=(10, 6))
        # Nota: 'hue' es para que cada barra tenga un color y evitar avisos de Seaborn
        sns.barplot(x='categoria', y='total', data=df, hue='categoria', palette='magma', legend=False)

        plt.title('Análisis de Ingresos por Categoría', fontsize=16, fontweight='bold')
        plt.xlabel('Categoría', fontsize=12)
        plt.ylabel('Ventas Totales ($)', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.5)

        # Guardamos el resultado
        plt.savefig('reporte_final_retail.png', dpi=300, bbox_inches='tight')
        print("✅ ¡Gráfico generado exitosamente como 'reporte_final_retail.png'!")
        plt.show()

except Exception as e:
    print(f"❌ Error crítico: {e}")