-- Filas Dim_Calendario; esperado 182
SELECT COUNT(*) FROM Dim_Calendario;

-- Filas Dim_Tienda; esperado 45
SELECT COUNT(*) FROM Dim_Tienda;

-- Filas Fact_Macro_Tienda; esperado 8190
SELECT COUNT(*) FROM Fact_Macro_Tienda;

-- Hechos sin tienda; esperado 0
SELECT COUNT(*) FROM Fact_Macro_Tienda f
        LEFT JOIN Dim_Tienda t ON f.tienda_sk=t.tienda_sk WHERE t.tienda_sk IS NULL;

-- Hechos sin calendario; esperado 0
SELECT COUNT(*) FROM Fact_Macro_Tienda f
        LEFT JOIN Dim_Calendario c ON f.fecha_key=c.fecha_key WHERE c.fecha_key IS NULL;

-- Grupos duplicados tienda-fecha; esperado 0
SELECT COUNT(*) FROM (
        SELECT tienda_sk,fecha_key FROM Fact_Macro_Tienda GROUP BY tienda_sk,fecha_key HAVING COUNT(*)>1);

-- Hechos fuera de vigencia; esperado 0
SELECT COUNT(*) FROM Fact_Macro_Tienda f
        JOIN Dim_Tienda t USING(tienda_sk) JOIN Dim_Calendario c USING(fecha_key)
        WHERE c.fecha<t.fecha_inicio OR (t.fecha_fin IS NOT NULL AND c.fecha>=t.fecha_fin);

-- Tiendas sin una única versión actual; esperado 0
SELECT COUNT(*) FROM (
        SELECT store_id FROM Dim_Tienda GROUP BY store_id HAVING SUM(es_actual)<>1);

-- Vigencias inválidas; esperado 0
SELECT COUNT(*) FROM Dim_Tienda WHERE
        (fecha_fin IS NOT NULL AND fecha_fin<=fecha_inicio)
        OR (es_actual=1 AND fecha_fin IS NOT NULL) OR (es_actual=0 AND fecha_fin IS NULL);

-- Pares de versiones solapadas; esperado 0
SELECT COUNT(*) FROM Dim_Tienda a JOIN Dim_Tienda b
        ON a.store_id=b.store_id AND a.tienda_sk<b.tienda_sk
        WHERE a.fecha_inicio<COALESCE(b.fecha_fin,'9999-12-31')
          AND b.fecha_inicio<COALESCE(a.fecha_fin,'9999-12-31');

-- Tiendas con cobertura distinta de 182 semanas; esperado 0
SELECT COUNT(*) FROM (
        SELECT t.store_id FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        GROUP BY t.store_id HAVING COUNT(*)<>182);

-- Claves de fecha inconsistentes; esperado 0
SELECT COUNT(*) FROM Dim_Calendario
        WHERE fecha_key<>CAST(replace(fecha,'-','') AS INTEGER);

PRAGMA foreign_key_check;
PRAGMA integrity_check;

-- Reconstrucción del origen
SELECT t.store_id AS Store,c.fecha AS Date,
    f.Temperature,f.Fuel_Price,f.CPI,f.Unemployment,
    f.MarkDown1,f.MarkDown2,f.MarkDown3,f.MarkDown4,f.MarkDown5
    FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
    JOIN Dim_Calendario c USING(fecha_key) ORDER BY t.store_id,c.fecha;
