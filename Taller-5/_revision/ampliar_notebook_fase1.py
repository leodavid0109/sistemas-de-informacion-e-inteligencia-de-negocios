"""Incorpora la Fase 1 aprobada, sin reconstruir las secciones previas."""
from pathlib import Path
import json
import textwrap

base = Path(__file__).resolve().parents[1]
archivo = base / "Taller_5.ipynb"
nb = json.loads(archivo.read_text(encoding="utf-8"))
if any(c["id"] == "fase1-000" for c in nb["cells"]):
    raise RuntimeError("La fase ya está incorporada. Editar la existente sin duplicarla.")
nuevas = []


def celda(tipo, texto):
    c = {"cell_type": tipo, "id": f"fase1-{len(nuevas):03d}", "metadata": {},
         "source": textwrap.dedent(texto).strip().splitlines(keepends=True)}
    if tipo == "code":
        c.update(execution_count=None, outputs=[])
    nuevas.append(c)


def md(texto):
    celda("markdown", texto)


def code(texto):
    celda("code", texto)


md('''
## Fase 1 — Modelo estrella construido y verificable

**Plan aprobado por el estudiante el 6 de diciembre de 2026:** «Apruebo el plan de la Fase 1. Procede a construir la base SQLite y ampliar el notebook, mantén actualizado el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 2».

El [plan de Fase 1](plan_fase_1.md) se conserva junto al informe. La Fase 0 está cerrada: se mantienen todas las filas y nulos; los MarkDown permanecen intactos; no se estiman CPI ni desempleo. El objetivo es transformar la tabla preparada en una base SQLite real, `bi.db`, con consultas que permitan comprobar sus resultados.

**Grano:** una observación de una tienda en una semana, identificada por el viernes correspondiente. No se inventan observaciones diarias ni semanas. Este criterio corresponde al componente de arquitectura de la rúbrica.
''')
md('''
### 1.1. Tablas, relaciones y convenciones

| Tabla | Clave primaria | Función y filas esperadas inicialmente |
|---|---|---|
| Dim_Calendario | fecha_key, entero AAAAMMDD | Contexto temporal de los 182 viernes observados |
| Dim_Tienda | tienda_sk, entero generado por SQLite | 45 versiones iniciales de tienda; store_id conserva el código de origen |
| Fact_Macro_Tienda | tienda_sk + fecha_key | 8.190 observaciones con nueve medidas y referencias a las dimensiones |

La fecha ISO se guarda como texto `AAAA-MM-DD`, formato comparable y verificable en SQLite. `semana` usa numeración ISO; `anio` es el año calendario, por lo que una futura agrupación por semana ISO deberá considerar también su año ISO. `es_festivo` y `es_actual` se guardan como 0/1.

Las vigencias son intervalos **[fecha_inicio, fecha_fin)**: el inicio está incluido y el fin excluido. Un fin nulo representa una versión abierta. El inicio disponible no es la fecha real de apertura de la tienda. Las medidas permiten `NULL`, mientras las claves del hecho son obligatorias.

La carga se prepara en memoria, se valida y se publica mediante un archivo temporal del proyecto. Las conexiones se cierran antes de reemplazar `bi.db`. Si la base existente no lleva la identificación del proyecto o contiene historia adicional, el notebook se detiene para protegerla. La repetición reconstruye la misma instantánea original, sin acumular filas; no es una carga incremental de nuevos cambios SCD.
''')
code(r'''
import sqlite3
from contextlib import closing
import os
import tempfile

ruta_bd = carpeta_datos / "bi.db"
salidas_fase1 = carpeta_datos / "salidas" / "fase_1"
salidas_fase1.mkdir(parents=True, exist_ok=True)
ID_PROYECTO = 0x46534935  # Identificador de esta base del taller.

esquema_sql = """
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
"""
assert ID_PROYECTO == 1179863349
print(f"SQLite {sqlite3.sqlite_version}; destino: {ruta_bd.name}")
print("Las tres tablas, sus claves y las restricciones están definidas.")
''')
md('''
### 1.2. Preparar la carga preservando la fuente

La clave de tienda se obtiene de SQLite al insertar una nueva versión, sin asignarle `Store`. En este primer histórico, los números pueden coincidir porque ambas secuencias comienzan en 1; la coincidencia no convierte al código de origen en la clave del modelo. Los hechos se vinculan consultando el código original y la vigencia de su versión.

La ausencia de pandas se convierte a `None`, que SQLite almacena como `NULL`. Los valores conocidos se conservan sin redondear. No se cambia de signo ninguna promoción ni se transforma un nulo en cero.
''')
code(r'''
def construir_modelo_en_memoria(datos):
    conexion = sqlite3.connect(":memory:")
    try:
        conexion.executescript(esquema_sql)
        if conexion.execute("PRAGMA foreign_keys").fetchone()[0] != 1:
            raise RuntimeError("No se habilitaron las claves externas.")
        if datos.groupby("Date")["IsHoliday"].nunique().gt(1).any():
            raise ValueError("Hay un festivo contradictorio para una fecha.")
        calendario = datos[["Date", "IsHoliday"]].drop_duplicates().sort_values("Date")
        filas_calendario = [
            (int(fecha.strftime("%Y%m%d")), fecha.strftime("%Y-%m-%d"),
             int(fecha.isocalendar().week), int(fecha.month), (int(fecha.month)-1)//3+1,
             int(fecha.year), int(festivo))
            for fecha, festivo in calendario.itertuples(index=False, name=None)
        ]
        with conexion:
            conexion.executemany("INSERT INTO Dim_Calendario VALUES (?,?,?,?,?,?,?)", filas_calendario)
            for store_id, fecha_inicio in datos.groupby("Store")["Date"].min().sort_index().items():
                conexion.execute(
                    "INSERT INTO Dim_Tienda(store_id,fecha_inicio,fecha_fin,es_actual) VALUES (?,?,NULL,1)",
                    (int(store_id), fecha_inicio.strftime("%Y-%m-%d")))

            versiones = {}
            for sk, store_id, inicio, fin in conexion.execute(
                    "SELECT tienda_sk,store_id,fecha_inicio,fecha_fin FROM Dim_Tienda"):
                versiones.setdefault(store_id, []).append((sk, inicio, fin))

            filas_hechos = []
            for fila in datos[["Store", "Date"] + medidas].sort_values(["Store", "Date"]).itertuples(index=False, name=None):
                store_id, fecha, *valores = fila
                fecha_iso = fecha.strftime("%Y-%m-%d")
                candidatas = [sk for sk, inicio, fin in versiones[int(store_id)]
                              if inicio <= fecha_iso and (fin is None or fecha_iso < fin)]
                if len(candidatas) != 1:
                    raise ValueError(f"La tienda {store_id} en {fecha_iso} no tiene una única versión válida.")
                valores_sql = [None if pd.isna(valor) else float(valor) for valor in valores]
                filas_hechos.append((candidatas[0], int(fecha.strftime("%Y%m%d")), *valores_sql))
            conexion.executemany("INSERT INTO Fact_Macro_Tienda VALUES (?,?,?,?,?,?,?,?,?,?,?)", filas_hechos)
        return conexion
    except Exception:
        conexion.close()
        raise

print("Carga definida: calendario observado, tiendas con claves generadas y hechos con vigencia.")
''')
md('''
### 1.3. Consultas de control y fidelidad

Las siguientes consultas comprueban la estructura real de SQLite. La comparación adicional reconstruye el código de tienda y la fecha desde las dimensiones, une cada observación con su origen y revisa sus nueve medidas. Se exige igualdad del patrón de nulos y una tolerancia absoluta de `1e-10` para los valores semanales; no se usa esa tolerancia para claves o conteos.
''')
code(r'''
consultas_control = {
    "Filas Dim_Calendario": ("SELECT COUNT(*) FROM Dim_Calendario", 182),
    "Filas Dim_Tienda": ("SELECT COUNT(*) FROM Dim_Tienda", 45),
    "Filas Fact_Macro_Tienda": ("SELECT COUNT(*) FROM Fact_Macro_Tienda", len(df)),
    "Hechos sin tienda": ("""SELECT COUNT(*) FROM Fact_Macro_Tienda f
        LEFT JOIN Dim_Tienda t ON f.tienda_sk=t.tienda_sk WHERE t.tienda_sk IS NULL""", 0),
    "Hechos sin calendario": ("""SELECT COUNT(*) FROM Fact_Macro_Tienda f
        LEFT JOIN Dim_Calendario c ON f.fecha_key=c.fecha_key WHERE c.fecha_key IS NULL""", 0),
    "Grupos duplicados tienda-fecha": ("""SELECT COUNT(*) FROM (
        SELECT tienda_sk,fecha_key FROM Fact_Macro_Tienda GROUP BY tienda_sk,fecha_key HAVING COUNT(*)>1)""", 0),
    "Hechos fuera de vigencia": ("""SELECT COUNT(*) FROM Fact_Macro_Tienda f
        JOIN Dim_Tienda t USING(tienda_sk) JOIN Dim_Calendario c USING(fecha_key)
        WHERE c.fecha<t.fecha_inicio OR (t.fecha_fin IS NOT NULL AND c.fecha>=t.fecha_fin)""", 0),
    "Tiendas sin una única versión actual": ("""SELECT COUNT(*) FROM (
        SELECT store_id FROM Dim_Tienda GROUP BY store_id HAVING SUM(es_actual)<>1)""", 0),
    "Vigencias inválidas": ("""SELECT COUNT(*) FROM Dim_Tienda WHERE
        (fecha_fin IS NOT NULL AND fecha_fin<=fecha_inicio)
        OR (es_actual=1 AND fecha_fin IS NOT NULL) OR (es_actual=0 AND fecha_fin IS NULL)""", 0),
    "Pares de versiones solapadas": ("""SELECT COUNT(*) FROM Dim_Tienda a JOIN Dim_Tienda b
        ON a.store_id=b.store_id AND a.tienda_sk<b.tienda_sk
        WHERE a.fecha_inicio<COALESCE(b.fecha_fin,'9999-12-31')
          AND b.fecha_inicio<COALESCE(a.fecha_fin,'9999-12-31')""", 0),
    "Tiendas con cobertura distinta de 182 semanas": ("""SELECT COUNT(*) FROM (
        SELECT t.store_id FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        GROUP BY t.store_id HAVING COUNT(*)<>182)""", 0),
    "Claves de fecha inconsistentes": ("""SELECT COUNT(*) FROM Dim_Calendario
        WHERE fecha_key<>CAST(replace(fecha,'-','') AS INTEGER)""", 0),
}
consulta_reconstruccion = """SELECT t.store_id AS Store,c.fecha AS Date,
    f.Temperature,f.Fuel_Price,f.CPI,f.Unemployment,
    f.MarkDown1,f.MarkDown2,f.MarkDown3,f.MarkDown4,f.MarkDown5
    FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
    JOIN Dim_Calendario c USING(fecha_key) ORDER BY t.store_id,c.fecha"""

def validar_modelo(conexion):
    resultados = [{"Control": nombre, "Observado": conexion.execute(sql).fetchone()[0], "Esperado": esperado}
                  for nombre, (sql, esperado) in consultas_control.items()]
    resultados.append({"Control": "Incumplimientos de claves externas",
                       "Observado": len(conexion.execute("PRAGMA foreign_key_check").fetchall()), "Esperado": 0})
    resultados.append({"Control": "Integridad interna de SQLite",
                       "Observado": conexion.execute("PRAGMA integrity_check").fetchone()[0], "Esperado": "ok"})
    reconstruidos = pd.read_sql_query(consulta_reconstruccion, conexion)
    origen = df[["Store", "Date"] + medidas].copy()
    origen["Date"] = origen["Date"].dt.strftime("%Y-%m-%d")
    pares = origen.merge(reconstruidos, on=["Store", "Date"], how="outer",
                         suffixes=("_origen", "_base"), indicator=True, validate="one_to_one")
    resultados.append({"Control": "Observaciones sin correspondencia con el CSV",
                       "Observado": int(pares["_merge"].ne("both").sum()), "Esperado": 0})
    fidelidad = []
    for columna in medidas:
        a = pares[f"{columna}_origen"].to_numpy(dtype=float, na_value=np.nan)
        b = pares[f"{columna}_base"].to_numpy(dtype=float, na_value=np.nan)
        distintos_nulos = int(np.not_equal(np.isnan(a), np.isnan(b)).sum())
        conocidos = ~np.isnan(a) & ~np.isnan(b)
        distintos_valores = int((~np.isclose(a[conocidos], b[conocidos], rtol=0, atol=1e-10)).sum())
        fidelidad.append({"Medida": columna, "Nulos origen": int(np.isnan(a).sum()),
                          "Nulos base": int(np.isnan(b).sum()), "Patrones nulos distintos": distintos_nulos,
                          "Valores distintos": distintos_valores})
    fidelidad = pd.DataFrame(fidelidad)
    resultados.append({"Control": "Diferencias en patrones de nulos",
                       "Observado": int(fidelidad["Patrones nulos distintos"].sum()), "Esperado": 0})
    resultados.append({"Control": "Diferencias en medidas conocidas",
                       "Observado": int(fidelidad["Valores distintos"].sum()), "Esperado": 0})
    festivos = pd.read_sql_query("SELECT fecha,es_festivo FROM Dim_Calendario ORDER BY fecha", conexion)
    origen_festivos = df[["Date", "IsHoliday"]].drop_duplicates().sort_values("Date")
    if len(festivos) != len(origen_festivos):
        raise AssertionError("El número de fechas del calendario no coincide.")
    diferencias_festivos = int(np.not_equal(festivos["es_festivo"].to_numpy(), origen_festivos["IsHoliday"].astype(int).to_numpy()).sum())
    resultados.append({"Control": "Diferencias en festivos", "Observado": diferencias_festivos, "Esperado": 0})
    controles_sql = pd.DataFrame(resultados)
    controles_sql["Cumple"] = controles_sql["Observado"] == controles_sql["Esperado"]
    if not controles_sql["Cumple"].all():
        raise AssertionError(controles_sql.loc[~controles_sql["Cumple"]].to_string(index=False))
    return controles_sql, fidelidad

print("Consultas SQL utilizadas para los controles estructurales:")
for nombre, (sql, esperado) in consultas_control.items():
    print(f"\n-- {nombre}. Esperado: {esperado}\n{sql};")
print("\n-- Controles nativos adicionales\nPRAGMA foreign_key_check;\nPRAGMA integrity_check;")
''')
code(r'''
def publicar_modelo_validado():
    if ruta_bd.exists():
        with closing(sqlite3.connect(ruta_bd.as_uri() + "?mode=ro", uri=True)) as anterior:
            if anterior.execute("PRAGMA application_id").fetchone()[0] != ID_PROYECTO:
                raise RuntimeError("La base existente no está identificada como este proyecto; no se reemplaza.")
            historia = anterior.execute("SELECT COUNT(*) FROM Dim_Tienda WHERE es_actual=0").fetchone()[0]
            if historia:
                raise RuntimeError("La base contiene historia adicional; esta reconstrucción inicial no la reemplaza.")
    temporal = None
    with closing(construir_modelo_en_memoria(df)) as modelo:
        controles_memoria, fidelidad_memoria = validar_modelo(modelo)
        try:
            descriptor, nombre_temporal = tempfile.mkstemp(prefix=".bi_fase1_", suffix=".db", dir=carpeta_datos)
            os.close(descriptor)
            temporal = Path(nombre_temporal)
            with closing(sqlite3.connect(temporal)) as destino:
                modelo.backup(destino)
                destino.commit()
            # El archivo anterior sigue intacto hasta completar la validación del temporal.
            with closing(sqlite3.connect(temporal)) as comprobacion:
                comprobacion.execute("PRAGMA foreign_keys=ON")
                validar_modelo(comprobacion)
            os.replace(temporal, ruta_bd)
        finally:
            if temporal is not None and temporal.exists():
                temporal.unlink()
    return controles_memoria, fidelidad_memoria

controles_fase1, fidelidad_fase1 = publicar_modelo_validado()
print(f"Base construida y publicada: {ruta_bd.name}")
controles_fase1
''')
code(r'''
print("Comparación de las nueve medidas entre origen y base:")
fidelidad_fase1
''')
md('''
### 1.4. Inspeccionar las tablas reales

Las muestras siguientes se consultan del archivo publicado. La tabla de hechos contiene las claves internas; al unirla con las dimensiones recuperamos el código original y la fecha legible. En `Dim_Tienda`, un fin vacío significa vigencia abierta, no un dato económico faltante.
''')
code(r'''
with closing(sqlite3.connect(ruta_bd.as_uri() + "?mode=ro", uri=True)) as lectura:
    muestra_calendario = pd.read_sql_query("SELECT * FROM Dim_Calendario ORDER BY fecha LIMIT 5", lectura)
    muestra_tiendas = pd.read_sql_query("SELECT * FROM Dim_Tienda ORDER BY tienda_sk LIMIT 5", lectura)
    muestra_hechos = pd.read_sql_query("""SELECT f.tienda_sk,t.store_id,f.fecha_key,c.fecha,
        f.Fuel_Price,f.CPI,f.Unemployment,f.MarkDown1
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) ORDER BY t.store_id,c.fecha LIMIT 5""", lectura)
print("Dim_Calendario:")
muestra_calendario
''')
code(r'''
print("Dim_Tienda:")
muestra_tiendas
''')
code(r'''
print("Hechos con su contexto reconstruido:")
muestra_hechos
''')
md('''
### 1.5. Historia de tienda y relación con el caso «Madrid»

El problema de historia citado por la guía se resuelve conservando el contexto que correspondía a cada hecho. Si solo se sobrescribe la ubicación de una tienda identificada por `store_id`, sus datos anteriores podrían aparecer atribuidos al nuevo lugar. SCD tipo 2 conserva otra versión y deja los hechos históricos vinculados a su versión original.

**Ejemplo exclusivamente didáctico, no cargado a `bi.db`:**

| tienda_sk ficticia | store_id ficticio | Contexto ilustrativo | fecha_inicio | fecha_fin exclusiva | es_actual |
|---:|---:|---|---|---|---:|
| 10001 | 900 | Ubicación anterior | 2010-02-05 | 2012-01-01 | 0 |
| 10002 | 900 | Madrid, nueva ubicación | 2012-01-01 | Abierta | 1 |

Un hecho de diciembre de 2011 conservaría la versión 10001; uno de enero de 2012 usaría la 10002. Se trata de una ilustración del mecanismo, no de una reconstrucción de cifras del caso de clase ni de una mudanza observada en este CSV. La columna de contexto de este ejemplo no se añadió a la dimensión real porque la fuente no la contiene.

La base publicada conserva **45 versiones iniciales**, todas actuales. Sus columnas de vigencia, la generación de claves y los controles de solapamiento la preparan para SCD tipo 2. Detectar cambios de atributos requerirá en el futuro una fuente que contenga esos atributos y un proceso incremental específico.
''')
md('''
### 1.6. Clasificación y agregación mensual con cobertura

Cada MarkDown se trata como flujo promocional sumable conforme al ejercicio, manteniendo su categoría separada y sin inferir una moneda o un significado comercial que no fue documentado. Las otras cuatro medidas describen niveles, tasas o precios unitarios, por lo que no se suman. Ninguna de las medidas suministradas requiere una clasificación semiaditiva.

El promedio de desempleo por semanas describe las tasas disponibles, no una tasa poblacional ponderada. El promedio de CPI describe el nivel del índice, no inflación. El precio promedio del combustible es un promedio semanal, no un precio ponderado por consumos desconocidos de cada tienda.
''')
code(r'''
clasificacion_medidas = pd.DataFrame([
    {"Medida": medida, "Tipo": "Aditiva (según la actividad)" if medida.startswith("MarkDown") else "No aditiva",
     "Regla mensual": "SUM por categoría" if medida.startswith("MarkDown") else "AVG de valores conocidos"}
    for medida in medidas
])
clasificacion_medidas
''')
code(r'''
partes_mensuales = []
for medida in medidas:
    operacion = "SUM" if medida.startswith("MarkDown") else "AVG"
    partes_mensuales.append(f"""SELECT t.store_id AS Store,substr(c.fecha,1,7) AS Mes,
        '{medida}' AS Medida,'{operacion}' AS Regla,
        COUNT(*) AS Semanas_esperadas,COUNT(f.{medida}) AS Valores_validos,
        ROUND(100.0*COUNT(f.{medida})/COUNT(*),2) AS Cobertura_pct,
        {operacion}(f.{medida}) AS Valor_mensual,
        CASE WHEN COUNT(f.{medida})=0 THEN 'Sin datos'
             WHEN COUNT(f.{medida})=COUNT(*) THEN 'Completa' ELSE 'Parcial' END AS Estado
        FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) GROUP BY t.store_id,substr(c.fecha,1,7)""")
consulta_mensual = "\nUNION ALL\n".join(partes_mensuales) + "\nORDER BY Store,Mes,Medida"
with closing(sqlite3.connect(ruta_bd.as_uri() + "?mode=ro", uri=True)) as lectura:
    agregados_mensuales = pd.read_sql_query(consulta_mensual, lectura)

# Contraste con una agregación independiente desde el DataFrame de origen.
largo_origen = df.assign(Mes=df["Date"].dt.strftime("%Y-%m")).melt(
    id_vars=["Store", "Mes"], value_vars=medidas, var_name="Medida", value_name="Valor")
grupos = largo_origen.groupby(["Store", "Mes", "Medida"])["Valor"]
mensual_origen = grupos.agg(Semanas_esperadas="size", Valores_validos="count", Promedio="mean").reset_index()
sumas_origen = grupos.sum(min_count=1).reset_index(name="Suma")
mensual_origen = mensual_origen.merge(sumas_origen, on=["Store", "Mes", "Medida"], validate="one_to_one")
mensual_origen["Esperado"] = mensual_origen["Promedio"].where(
    ~mensual_origen["Medida"].str.startswith("MarkDown"), mensual_origen["Suma"])
contraste = agregados_mensuales.merge(mensual_origen, on=["Store", "Mes", "Medida"],
                                     suffixes=("_sql", "_origen"), validate="one_to_one", how="outer", indicator=True)
assert contraste["_merge"].eq("both").all()
assert contraste["Semanas_esperadas_sql"].eq(contraste["Semanas_esperadas_origen"]).all()
assert contraste["Valores_validos_sql"].eq(contraste["Valores_validos_origen"]).all()
valor_sql = contraste["Valor_mensual"].to_numpy(dtype=float, na_value=np.nan)
valor_origen = contraste["Esperado"].to_numpy(dtype=float, na_value=np.nan)
assert np.isclose(valor_sql, valor_origen, rtol=0, atol=1e-8, equal_nan=True).all()
assert agregados_mensuales.loc[agregados_mensuales["Valores_validos"].eq(0), "Valor_mensual"].isna().all()

print(f"Se verificaron {len(agregados_mensuales):,} resúmenes tienda-mes-medida contra el origen.")
print("Muestra de marzo de 2012, tienda 1:")
agregados_mensuales.loc[(agregados_mensuales["Store"] == 1) & (agregados_mensuales["Mes"] == "2012-03")]
''')
md('''
**Cómo leer la cobertura.** Las semanas esperadas son las que existen para ese mes en el histórico del proyecto. Un estado «Completa» indica que todas ellas tienen valor para esa medida. «Parcial» indica que el promedio o la suma solo usa una parte; no es una estimación de lo desconocido. «Sin datos» mantiene `NULL`, que puede mostrarse como `NaN` en la tabla de pandas. SQLite no convierte una suma completamente ausente en cero.
''')
code(r'''
print("Ejemplos de ausencia total y cobertura parcial; los valores ausentes no se rellenan:")
ejemplos_cobertura = pd.concat([
    agregados_mensuales.loc[(agregados_mensuales["Store"] == 1) & (agregados_mensuales["Mes"] == "2013-06") &
                           agregados_mensuales["Medida"].isin(["CPI", "Unemployment"])],
    agregados_mensuales.loc[(agregados_mensuales["Store"] == 1) & (agregados_mensuales["Mes"] == "2010-03") &
                           agregados_mensuales["Medida"].eq("MarkDown1")],
    agregados_mensuales.loc[agregados_mensuales["Estado"].eq("Parcial")].head(3),
], ignore_index=True)
ejemplos_cobertura
''')
md('''
### 1.7. Decisión de arquitectura — dos párrafos

El modelo usa una clave de fecha entera `AAAAMMDD` porque identifica un día estable y es legible y ordenable. Para tienda, `store_id` identifica la entidad de origen, mientras `tienda_sk` identifica una versión y es generado por SQLite. Como ilustra el problema de historia del caso «Madrid» citado en la guía, sobrescribir la ubicación o región haría que hechos anteriores se interpretaran con el contexto nuevo. SCD tipo 2 conserva la versión anterior y crea otra clave con nuevas vigencias, manteniendo cada hecho vinculado a su contexto temporal. El CSV solo permite cargar 45 versiones iniciales; el ejemplo de cambio se mantiene separado y no se presenta como historia observada.

Temperature, Fuel_Price, CPI y Unemployment son medidas no aditivas: se resumen por mes mediante promedios de semanas conocidas, indicando cobertura; el CPI no se interpreta como inflación ni la media de tasas como una tasa poblacional ponderada. Cada MarkDown se trata como aditivo según la actividad y se suma por separado, conservando signos y sin inferir unidades no documentadas. No hay una medida semiaditiva en este archivo. Toda agregación informa observaciones válidas y esperadas; si no hay datos conserva un nulo y, si hay solo una parte, identifica el resultado como parcial. Así se evita que la falta de información se convierta en una afirmación de valor cero.
''')
md('''
### 1.8. Guardar las evidencias y cerrar la ejecución

Los archivos de control permiten revisar el modelo sin depender de una afirmación del asistente. Se guardan el esquema, las consultas, las muestras, la clasificación y los agregados con cobertura. La reproducción adicional desde un proceso nuevo y la revisión personal del estudiante se registran en la bitácora; no se confunden con estos controles automáticos.
''')
code(r'''
evidencias_fase1 = {
    "controles_modelo": controles_fase1, "fidelidad_medidas": fidelidad_fase1,
    "muestra_calendario": muestra_calendario, "muestra_tiendas": muestra_tiendas,
    "muestra_hechos_contexto": muestra_hechos, "clasificacion_medidas": clasificacion_medidas,
    "agregados_mensuales_cobertura": agregados_mensuales, "ejemplos_cobertura": ejemplos_cobertura,
}
for nombre, tabla in evidencias_fase1.items():
    tabla.to_csv(salidas_fase1 / f"{nombre}.csv", index=False, encoding="utf-8-sig")
(salidas_fase1 / "modelo_estrella.sql").write_text(esquema_sql, encoding="utf-8")
sql_controles = "\n\n".join(f"-- {nombre}; esperado {esperado}\n{sql};" for nombre, (sql, esperado) in consultas_control.items())
sql_controles += "\n\nPRAGMA foreign_key_check;\nPRAGMA integrity_check;\n\n-- Reconstrucción del origen\n" + consulta_reconstruccion + ";\n"
(salidas_fase1 / "controles.sql").write_text(sql_controles, encoding="utf-8")
(salidas_fase1 / "agregacion_mensual.sql").write_text(consulta_mensual + ";\n", encoding="utf-8")
if hashlib.sha256(archivo_csv.read_bytes()).hexdigest() != hash_entrada:
    raise RuntimeError("El CSV original cambió durante la fase.")
resumen_fase1 = {
    "fase": 1, "base": ruta_bd.name, "motor": "SQLite", "version_sqlite": sqlite3.sqlite_version,
    "grano": "Una tienda en una semana", "dim_calendario": 182, "dim_tienda": 45,
    "hechos": len(df), "controles_cumplidos": int(controles_fase1["Cumple"].sum()),
    "controles_totales": len(controles_fase1), "diferencias_medidas": int(fidelidad_fase1["Valores distintos"].sum()),
    "diferencias_patrones_nulos": int(fidelidad_fase1["Patrones nulos distintos"].sum()),
    "agregados_mensuales_verificados": len(agregados_mensuales),
    "agregados_sin_datos": int(agregados_mensuales["Estado"].eq("Sin datos").sum()),
    "agregados_parciales": int(agregados_mensuales["Estado"].eq("Parcial").sum()),
    "sha256_csv_original": hash_entrada, "fuente_sin_modificaciones": True,
    "politica_nulos": "Conservar todos los nulos; sin imputación. MarkDown intacto.",
    "scd2": "Estructura preparada; 45 versiones iniciales reales; ejemplo hipotético separado.",
    "verificacion_personal_fase1": "Pendiente del estudiante; Fase 2 no iniciada.",
}
(salidas_fase1 / "resumen_fase_1.json").write_text(json.dumps(resumen_fase1, ensure_ascii=False, indent=2), encoding="utf-8")
ESTADO_INFORME = "Fase 0 cerrada; Fase 1 ejecutada, pendiente de verificación del estudiante; Fase 2 no iniciada"
print(f"Guardadas {len(evidencias_fase1)} tablas, tres archivos SQL y un resumen de Fase 1.")
print(ESTADO_INFORME)
''')
md('''
### 1.9. Verificación personal antes de Fase 2

| Punto | Evidencia a revisar | Estado del estudiante |
|---|---|---|
| Construcción real | Abrir `bi.db` y comprobar las tres tablas; revisar 1.4 | Pendiente |
| Conteos y relaciones | Sección 1.3: 182 fechas, 45 versiones y 8.190 hechos; controles sin errores | Pendiente |
| Conservación de datos | Tabla de fidelidad: valores y nulos sin diferencias | Pendiente |
| Significado de claves e historia | Secciones 1.1, 1.2 y 1.5; distinguir entidad y versión | Pendiente |
| Agregación y cobertura | Sección 1.6; nulos y resultados parciales identificados | Pendiente |

La ejecución está preparada para revisión. La Fase 1 se cerrará cuando el estudiante comunique sus comprobaciones y confirme el cierre. La Fase 2 conserva su requisito de planificación y aprobación previa.
''')

# Conservar el contenido previo y actualizar únicamente estados ya confirmados.
for c in nb["cells"]:
    s = "".join(c["source"])
    if c["cell_type"] == "markdown":
        s = s.replace("Fase 1 planificada y pendiente de aprobación; sin ejecución.",
                      "Fase 1 aprobada y ejecutada; pendiente de revisión personal. Fase 2 no iniciada.")
        s = s.replace("El plan de Fase 1 queda pendiente de aprobación.",
                      "El plan de Fase 1 fue aprobado en una intervención posterior; su ejecución se documenta más abajo.")
        s = s.replace("La Fase 1 no está aprobada.", "La Fase 1 fue aprobada posteriormente; sus resultados requieren revisión personal.")
        s = s.replace("La Fase 1 no está iniciada.", "La ejecución de Fase 1 se documenta más abajo; la Fase 2 no está iniciada.")
        s = s.replace("No se ha construido aún `bi.duckdb` o `bi.db`.", "La construcción de `bi.db` se documenta en la Fase 1.")
        s = s.replace("Modelo estrella y decisión de arquitectura (Fase 1); simulación y presupuesto (Fase 2);",
                      "Simulación y presupuesto (Fase 2);")
        s = s.replace("especialmente diapositivas 8 y 149 para unidad de observación y controles de Fase 0.",
                      "especialmente diapositivas 8 y 149 para controles, y 16–18 y 35–37 para claves, aditividad e historia.")
    elif c["id"] == "fase0-030":
        s = s.replace("Pendiente; no equivale a los controles automáticos del asistente.",
                      "Fechas, conteos y faltantes confirmados; Fase 0 cerrada por el estudiante el 06/12/2026.")
        s = s.replace("Fase 0 ejecutada. Pendiente: revisión personal del estudiante. Fase 1 no iniciada.",
                      "Fase 0 reproducida; cerrada por el estudiante el 06/12/2026. Continuar con la Fase 1 aprobada.")
    c["source"] = s.splitlines(keepends=True)

nb["cells"] = [c for c in nb["cells"] if c["id"] != "fase1-planificacion"]
pos = next(i for i,c in enumerate(nb["cells"]) if c["id"] == "fase0-032")
nb["cells"][pos:pos] = nuevas
nb["metadata"]["taller5"].update({"fase": 1, "aprobacion_fase1": "2026-12-06; confirmación expresa en registro_chat.md"})
archivo.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Añadidas {len(nuevas)} celdas de Fase 1; {len(nb['cells'])} celdas totales.")
