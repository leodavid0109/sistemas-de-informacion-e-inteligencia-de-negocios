SELECT c.fecha AS Fecha,
    AVG(f.Fuel_Price) AS Precio_promedio_USD_galon,
    COUNT(*) AS Filas,COUNT(f.Fuel_Price) AS Precios_validos,
    COUNT(DISTINCT t.store_id) AS Tiendas
    FROM Fact_Macro_Tienda f JOIN Dim_Calendario c USING(fecha_key)
    JOIN Dim_Tienda t USING(tienda_sk)
    GROUP BY c.fecha ORDER BY c.fecha;
