-- ==============================================================================
-- PROYECTO RETAIL: Transformación de Datos (Capa Bronze -> Capa Silver)
-- Motor: PostgreSQL
-- Objetivo: Estandarizar fechas, cadenas de texto y convertir tipos de datos
-- ==============================================================================

-- 1. Crear la vista limpia o tabla transformada para que Streamlit la consuma.
CREATE OR REPLACE VIEW ventas_clean AS
SELECT 
    id_venta,
    
    -- Estandarización de fechas: 
    -- Se manejan los casos sucios (ej. '29/03/25' o '2025.03.29') y se pasan a DATE nativo de Postgres.
    CAST(
        CASE 
            WHEN fecha LIKE '%/%' THEN to_char(to_date(fecha, 'DD/MM/YY'), 'YYYY-MM-DD')
            WHEN fecha LIKE '%.%' THEN replace(fecha, '.', '-')
            ELSE fecha
        END AS DATE
    ) AS fecha,
    
    id_producto,
    nombre_producto,
    categoria,
    
    -- Limpieza de ciudad: Forzamos mayúsculas y quitamos espacios al inicio y final
    UPPER(TRIM(ciudad)) AS ciudad,
    
    -- Casteos de cantidad a entero
    CAST(cantidad AS INTEGER) AS cantidad,
    
    -- Limpieza de precios: Eliminamos puntos de miles si entraron como cadenas
    CAST(REPLACE(precio_unitario, '.', '') AS NUMERIC) AS precio_unitario,
    CAST(REPLACE(total_venta, '.', '') AS NUMERIC) AS total_venta

FROM 
    ventas_raw;
