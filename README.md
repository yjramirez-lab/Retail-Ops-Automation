📊 Retail-Ops: Sistema de Automatización y Análisis de Ventas

Este proyecto implementa un pipeline de datos de extremo a extremo (End-to-End) para una empresa de Retail, transformando datos transaccionales en un Dashboard interactivo de toma de decisiones.

🚀 Características Principales

![Demo del Dashboard en Vivo interactivamente](retail_dashboard_demo.webp)

Generación de Datos: Script para crear 5,000+ registros de ventas sintéticos con errores controlados para pruebas.

Pipeline ETL: Ingesta automática desde Python hacia PostgreSQL usando SQLAlchemy.

Limpieza de Datos (Capa Silver): Transformación avanzada en SQL para estandarizar fechas, categorías y normalizar tipos de datos numéricos.

Dashboard Interactivo: Aplicación web construida en Streamlit que permite filtrar por ciudad, categoría y analizar tendencias temporales.

🛠️ Herramientas Utilizadas

Lenguaje: Python 3.13

Base de Datos: PostgreSQL

Librerías Clave: Pandas, SQLAlchemy, Seaborn, Streamlit.

Gestión SQL: DBeaver.

📁 Estructura del Repositorio

00_generador_masivo.py: Crea el dataset de prueba (CSV).

01_ingesta_datos.py: Sube los datos a la capa Bronze de PostgreSQL.

02_visualizacion_datos.py: Script para reportes estáticos en PNG.

app_retail.py: El corazón de la aplicación web interactiva.

💡 Desafíos Superados

Durante el desarrollo se resolvió un conflicto crítico de Encoding (UTF-8) en entornos Windows, asegurando que los caracteres especiales y tildes en las credenciales de base de datos no interrumpieran el flujo de datos.

## ⚙️ Cómo ejecutar este proyecto localmente

1. Clona el repositorio.
2. Crea un entorno virtual e instala las dependencias: `pip install -r requirements.txt`.
3. Renombra `.env.example` a `.env` y coloca tu contraseña de PostgreSQL local.
4. Ejecuta los scripts en orden:
   - `python 00_generador_masivo.py`
   - `python 01_ingesta_datos.py` (Asegúrate de ejecutar tus limpiezas SQL en BD).
   - `streamlit run app_retail.py`
