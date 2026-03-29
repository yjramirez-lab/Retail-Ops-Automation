import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 1. Configuración de parámetros
n_filas = 5000
ciudades = ['BOGOTA', 'bogota', 'MEDELLIN', 'Cali', 'BARRANQUILLA', 'BOGOTÁ', '  MEDELLIN  ']
categorias = ['Tech', 'Home', 'Fashion', 'Grocery']
productos = {
    'Tech': ['Monitor 4K', 'Teclado Mecánico', 'Mouse Gamer', 'Laptop Pro'],
    'Home': ['Lámpara LED', 'Silla Ergonómica', 'Cafetera', 'Escritorio'],
    'Fashion': ['Camiseta Algodón', 'Jeans Slim', 'Chaqueta Impermeable'],
    'Grocery': ['Café Premium', 'Snacks Orgánicos', 'Bebida Energética']
}

# 2. Generación aleatoria de datos
data = []
fecha_inicio = datetime(2025, 1, 1)

for i in range(n_filas):
    cat = random.choice(categorias)
    prod = random.choice(productos[cat])
    ciudad = random.choice(ciudades)
    cant = random.randint(1, 10)
    precio = random.randint(50, 2000) * 1000 # Precios en miles de pesos
    
    # Generar fechas con diferentes formatos para probar la limpieza
    dias_extra = random.randint(0, 450)
    fecha_obj = fecha_inicio + timedelta(days=dias_extra)
    formatos = ["%Y-%m-%d", "%d/%m/%y", "%Y.%m.%d"]
    fecha_str = fecha_obj.strftime(random.choice(formatos))
    
    data.append([
        f"V-{1000 + i}",
        fecha_str,
        f"P-{random.randint(100, 999)}",
        prod,
        cat,
        ciudad,
        cant,
        f"{precio:,}".replace(",", "."), # Precio con punto de miles
        cant * precio
    ])

# 3. Crear DataFrame y guardar en CSV
columnas = ['id_venta', 'fecha', 'id_producto', 'nombre_producto', 'categoria', 'ciudad', 'cantidad', 'precio_unitario', 'total_venta']
df_masivo = pd.DataFrame(data, columns=columnas)

# Guardar archivo físico
df_masivo.to_csv('ventas_masivas_dirty.csv', index=False)
print(f"✅ ¡Archivo 'ventas_masivas_dirty.csv' generado con {n_filas} filas!")