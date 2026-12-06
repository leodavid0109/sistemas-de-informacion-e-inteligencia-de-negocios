SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'Temperature' AS Medida,'AVG' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.Temperature) AS Valores_validos,
        ROUND(100.0*COUNT(f.Temperature)/COUNT(*),2) AS Cobertura_pct,
        AVG(f.Temperature) AS Valor_mensual,
        CASE WHEN COUNT(f.Temperature)=0 THEN 'Sin datos'
             WHEN COUNT(f.Temperature)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'Fuel_Price' AS Medida,'AVG' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.Fuel_Price) AS Valores_validos,
        ROUND(100.0*COUNT(f.Fuel_Price)/COUNT(*),2) AS Cobertura_pct,
        AVG(f.Fuel_Price) AS Valor_mensual,
        CASE WHEN COUNT(f.Fuel_Price)=0 THEN 'Sin datos'
             WHEN COUNT(f.Fuel_Price)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'CPI' AS Medida,'AVG' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.CPI) AS Valores_validos,
        ROUND(100.0*COUNT(f.CPI)/COUNT(*),2) AS Cobertura_pct,
        AVG(f.CPI) AS Valor_mensual,
        CASE WHEN COUNT(f.CPI)=0 THEN 'Sin datos'
             WHEN COUNT(f.CPI)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'Unemployment' AS Medida,'AVG' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.Unemployment) AS Valores_validos,
        ROUND(100.0*COUNT(f.Unemployment)/COUNT(*),2) AS Cobertura_pct,
        AVG(f.Unemployment) AS Valor_mensual,
        CASE WHEN COUNT(f.Unemployment)=0 THEN 'Sin datos'
             WHEN COUNT(f.Unemployment)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'MarkDown1' AS Medida,'SUM' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.MarkDown1) AS Valores_validos,
        ROUND(100.0*COUNT(f.MarkDown1)/COUNT(*),2) AS Cobertura_pct,
        SUM(f.MarkDown1) AS Valor_mensual,
        CASE WHEN COUNT(f.MarkDown1)=0 THEN 'Sin datos'
             WHEN COUNT(f.MarkDown1)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'MarkDown2' AS Medida,'SUM' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.MarkDown2) AS Valores_validos,
        ROUND(100.0*COUNT(f.MarkDown2)/COUNT(*),2) AS Cobertura_pct,
        SUM(f.MarkDown2) AS Valor_mensual,
        CASE WHEN COUNT(f.MarkDown2)=0 THEN 'Sin datos'
             WHEN COUNT(f.MarkDown2)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'MarkDown3' AS Medida,'SUM' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.MarkDown3) AS Valores_validos,
        ROUND(100.0*COUNT(f.MarkDown3)/COUNT(*),2) AS Cobertura_pct,
        SUM(f.MarkDown3) AS Valor_mensual,
        CASE WHEN COUNT(f.MarkDown3)=0 THEN 'Sin datos'
             WHEN COUNT(f.MarkDown3)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'MarkDown4' AS Medida,'SUM' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.MarkDown4) AS Valores_validos,
        ROUND(100.0*COUNT(f.MarkDown4)/COUNT(*),2) AS Cobertura_pct,
        SUM(f.MarkDown4) AS Valor_mensual,
        CASE WHEN COUNT(f.MarkDown4)=0 THEN 'Sin datos'
             WHEN COUNT(f.MarkDown4)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
UNION ALL
SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        'MarkDown5' AS Medida,'SUM' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.MarkDown5) AS Valores_validos,
        ROUND(100.0*COUNT(f.MarkDown5)/COUNT(*),2) AS Cobertura_pct,
        SUM(f.MarkDown5) AS Valor_mensual,
        CASE WHEN COUNT(f.MarkDown5)=0 THEN 'Sin datos'
             WHEN COUNT(f.MarkDown5)=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)
ORDER BY Store,Mes,Medida;
