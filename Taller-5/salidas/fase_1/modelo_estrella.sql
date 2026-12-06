
PRAGMA foreign_keys = ON;
PRAGMA application_id = 1179863349;
PRAGMA user_version = 1;

CREATE TABLE Dim_Calendario (
    fecha_key INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL UNIQUE CHECK(length(fecha)=10 AND date(fecha) IS NOT NULL AND date(fecha)=fecha),
    semana INTEGER NOT NULL CHECK(semana BETWEEN 1 AND 53),
    mes INTEGER NOT NULL CHECK(mes BETWEEN 1 AND 12),
    trimestre INTEGER NOT NULL CHECK(trimestre BETWEEN 1 AND 4),
    anio INTEGER NOT NULL,
    es_festivo INTEGER NOT NULL CHECK(es_festivo IN (0,1)),
    CHECK(fecha_key = CAST(replace(fecha,'-','') AS INTEGER)),
    CHECK(CAST(strftime('%w',fecha) AS INTEGER)=5),
    CHECK(mes=CAST(strftime('%m',fecha) AS INTEGER)),
    CHECK(anio=CAST(strftime('%Y',fecha) AS INTEGER)),
    CHECK(trimestre=((mes-1)/3)+1)
);

CREATE TABLE Dim_Tienda (
    tienda_sk INTEGER PRIMARY KEY AUTOINCREMENT,
    store_id INTEGER NOT NULL,
    fecha_inicio TEXT NOT NULL CHECK(length(fecha_inicio)=10 AND date(fecha_inicio) IS NOT NULL AND date(fecha_inicio)=fecha_inicio),
    fecha_fin TEXT CHECK(fecha_fin IS NULL OR (length(fecha_fin)=10 AND date(fecha_fin) IS NOT NULL AND date(fecha_fin)=fecha_fin)),
    es_actual INTEGER NOT NULL CHECK(es_actual IN (0,1)),
    UNIQUE(store_id,fecha_inicio),
    CHECK(fecha_fin IS NULL OR fecha_fin>fecha_inicio),
    CHECK((es_actual=1 AND fecha_fin IS NULL) OR (es_actual=0 AND fecha_fin IS NOT NULL))
);
CREATE UNIQUE INDEX una_version_actual ON Dim_Tienda(store_id) WHERE es_actual=1;

CREATE TRIGGER tienda_sin_solapamiento_insert
BEFORE INSERT ON Dim_Tienda
BEGIN
    SELECT RAISE(ABORT,'Vigencias superpuestas para la tienda')
    WHERE EXISTS (
        SELECT 1 FROM Dim_Tienda t
        WHERE t.store_id=NEW.store_id
          AND NEW.fecha_inicio<COALESCE(t.fecha_fin,'9999-12-31')
          AND t.fecha_inicio<COALESCE(NEW.fecha_fin,'9999-12-31')
    );
END;
CREATE TRIGGER tienda_sin_solapamiento_update
BEFORE UPDATE ON Dim_Tienda
BEGIN
    SELECT RAISE(ABORT,'Vigencias superpuestas para la tienda')
    WHERE EXISTS (
        SELECT 1 FROM Dim_Tienda t
        WHERE t.store_id=NEW.store_id AND t.tienda_sk<>NEW.tienda_sk
          AND NEW.fecha_inicio<COALESCE(t.fecha_fin,'9999-12-31')
          AND t.fecha_inicio<COALESCE(NEW.fecha_fin,'9999-12-31')
    );
END;

CREATE TABLE Fact_Macro_Tienda (
    tienda_sk INTEGER NOT NULL REFERENCES Dim_Tienda(tienda_sk),
    fecha_key INTEGER NOT NULL REFERENCES Dim_Calendario(fecha_key),
    Temperature REAL, Fuel_Price REAL, CPI REAL, Unemployment REAL,
    MarkDown1 REAL, MarkDown2 REAL, MarkDown3 REAL, MarkDown4 REAL, MarkDown5 REAL,
    PRIMARY KEY(tienda_sk,fecha_key)
);
CREATE INDEX hechos_por_fecha ON Fact_Macro_Tienda(fecha_key);
