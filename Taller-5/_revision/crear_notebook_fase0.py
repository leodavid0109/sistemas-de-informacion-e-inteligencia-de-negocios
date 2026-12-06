"""Construye el informe; las celdas se ejecutan por separado después de crearlo."""
from pathlib import Path
import json
import textwrap
import sys

BASE = Path(__file__).resolve().parents[1]
cells = []


def add(kind, source):
    cell = {
        "cell_type": kind,
        "id": f"fase0-{len(cells):03d}",
        "metadata": {},
        "source": textwrap.dedent(source).strip().splitlines(keepends=True),
    }
    if kind == "code":
        cell.update(execution_count=None, outputs=[])
    cells.append(cell)


def md(source):
    add("markdown", source)


def code(source):
    add("code", source)


md('''
# Taller 5: modelado dimensional, simulación y decisiones visuales

**Estudiante:** Leonard David Vivas Dallos  
**Asignatura:** Sistemas de Información e Inteligencia de Negocios  
**Avance de este informe:** Fase 0 — Ingesta y calidad. Fases posteriores pendientes de planificación y aprobación.

Se utiliza **Codex en lugar de Antigravity**, siguiendo el proceso de planificación, aprobación, ejecución y supervisión. El estudiante comunicó autorización para entregar este Jupyter Notebook en reemplazo del PDF del informe. El cuaderno integra código reproducible, resultados y explicación; los demás entregables de la actividad se conservan.

El propósito del taller es organizar el histórico del entorno de las tiendas y, en fases posteriores, recomendar un presupuesto de combustible con un riesgo explícito. **En esta fase se revisan los datos; todavía no se construye el modelo estrella ni se simula el presupuesto.**
''')
md('''
## 0.1. Alcance aprobado y trazabilidad

El 3 de diciembre de 2026 el estudiante aprobó el plan de la Fase 0 y solicitó dos formas de acceso: Google Colab mediante Drive y lectura local, siendo esta última la utilizada en el proyecto.

**Entrada:** `U4_sales_forecasting_train.csv`, suministrado con la actividad.  
**Proceso:** revisar estructura, tipos, fechas, duplicados y ausencia de datos.  
**Salida:** controles, tablas de calidad y una política de tratamiento documentada.

El [plan aprobado](plan_fase_0.md), el [registro del chat](registro_chat.md) y la [bitácora de supervisión](bitacora.md) acompañan este informe. Las comprobaciones automáticas de Codex no se presentan como verificaciones personales del estudiante. La revisión de este último permanece pendiente.

Las salidas guardadas proceden de ejecutar secuencialmente las celdas Python en un proceso local limpio. El entorno de preparación no dispone de un kernel Jupyter; se capturaron los resultados reales de las celdas y se guardaron en el formato del notebook. La conexión autenticada con Drive no se ejecutó en esta revisión.
''')
md('''
## 0.2. Cómo ejecutar y elegir la fuente

**Opción local — utilizada:** conserva este notebook y el CSV en `Taller 5`. Deja `MODO_CARGA = "local"` y ejecuta todas las celdas en orden. Se busca el CSV en la carpeta de trabajo o en su subcarpeta `Taller 5`. Si abres Jupyter desde otra ubicación, asigna su ruta a `RUTA_LOCAL`.

**Opción Colab:** sube el CSV a una carpeta de tu Drive, abre este notebook en Colab, cambia `MODO_CARGA` a `"colab"` y ajusta `RUTA_DRIVE`. Al ejecutar, Google solicitará autorización para montar Drive. Después se usan las mismas celdas de lectura y revisión. Las salidas se guardan junto al CSV, en Drive. Esta opción sigue el montaje y la selección de carpeta del Taller 4.

Solo se ejecuta la alternativa seleccionada. Aquí «subir» en Colab significa copiar previamente el archivo a Drive; en local no hay carga a la nube. No hace falta ejecutar el cuaderno de apoyo `Unidad_5.ipynb`.

En Jupyter o VS Code, selecciona un kernel de Python con `pandas` y `numpy`. El archivo `README.md` incluye las instrucciones y dependencias. Reinicia el kernel y ejecuta todo para descartar variables antiguas. Las siguientes celdas guardan únicamente las salidas de esta fase y no modifican el CSV.
''')
code(r'''
from pathlib import Path
import csv
import hashlib
import json
import platform
import numpy as np
import pandas as pd

# Cambia solo este selector para elegir entre las dos alternativas.
MODO_CARGA = "local"  # Valores permitidos: "local" o "colab".
RUTA_LOCAL = None  # Ejemplo: Path(r"C:/mi_carpeta/Taller 5").
RUTA_DRIVE = "/content/drive/MyDrive/Sistemas de Información e Inteligencia de Negocios /Unidad 5"
NOMBRE_CSV = "U4_sales_forecasting_train.csv"

if MODO_CARGA not in {"local", "colab"}:
    raise ValueError('MODO_CARGA debe ser "local" o "colab".')

print(f"Modo seleccionado: {MODO_CARGA}")
print(f"Python {platform.python_version()} | pandas {pd.__version__} | numpy {np.__version__}")
''')
md('''
### Alternativa A: montar Google Drive en Colab

La importación de `google.colab` solo ocurre si eliges `"colab"`. En un computador local, esta celda se omite automáticamente y no solicita credenciales.
''')
code(r'''
if MODO_CARGA == "colab":
    try:
        from google.colab import drive
    except ImportError as exc:
        raise RuntimeError('La opción "colab" debe ejecutarse en Google Colab. En tu PC usa "local".') from exc
    drive.mount("/content/drive")
    carpeta_datos = Path(RUTA_DRIVE).expanduser().resolve()
    if not (carpeta_datos / NOMBRE_CSV).is_file():
        raise FileNotFoundError(f"Ajusta RUTA_DRIVE: no se encontró {NOMBRE_CSV} en {carpeta_datos}")
    print(f"Carpeta de Drive: {carpeta_datos}")
else:
    print("Alternativa Colab omitida: se utilizará la carpeta local.")
''')
md('''
### Alternativa B: leer desde la carpeta local

Se comprueba que el archivo exista antes de continuar. Una ruta manual incorrecta produce un error explícito; no se sustituye silenciosamente por otro archivo. La búsqueda es limitada a la carpeta de trabajo y `Taller 5`, sin recorrer todo el computador.
''')
code(r'''
if MODO_CARGA == "local":
    candidatas = ([Path(RUTA_LOCAL).expanduser()] if RUTA_LOCAL is not None
                  else [Path.cwd(), Path.cwd() / "Taller 5"])
    carpeta_datos = next((p.resolve() for p in candidatas if (p / NOMBRE_CSV).is_file()), None)
    if carpeta_datos is None:
        raise FileNotFoundError(f"No se encontró {NOMBRE_CSV}. Abre el notebook desde Taller 5 o ajusta RUTA_LOCAL.")
    print(f"Carpeta local: {carpeta_datos}")
else:
    print("Alternativa local omitida: se conserva la carpeta de Drive.")

archivo_csv = carpeta_datos / NOMBRE_CSV
carpeta_salidas = carpeta_datos / "salidas" / "fase_0"
carpeta_salidas.mkdir(parents=True, exist_ok=True)
hash_entrada = hashlib.sha256(archivo_csv.read_bytes()).hexdigest()
print(f"Archivo de entrada: {archivo_csv.name}")
print(f"SHA-256 original: {hash_entrada}")
''')
md('''
## 0.3. Leer el archivo y comprobar su estructura

Primero se conserva una copia textual (`df_original`) para identificar los marcadores de ausencia y contrastar las fechas. No se permite omitir filas mal formadas. Se comprueba el encabezado físico, incluyendo columnas repetidas, antes de convertir los datos.

El nombre del archivo contiene “sales_forecasting”, pero las columnas suministradas describen factores del entorno y promociones: no hay una medida de ventas en esta base. La unidad esperada es **una tienda en una semana**.
''')
code(r'''
columnas_esperadas = ["Store", "Date", "Temperature", "Fuel_Price", "MarkDown1", "MarkDown2",
                      "MarkDown3", "MarkDown4", "MarkDown5", "CPI", "Unemployment", "IsHoliday"]
with archivo_csv.open(encoding="utf-8-sig", newline="") as f:
    encabezado = next(csv.reader(f))
if len(encabezado) != len(set(encabezado)):
    raise ValueError("El encabezado contiene columnas repetidas.")
if set(encabezado) != set(columnas_esperadas):
    raise ValueError(f"Encabezado distinto al esperado: {encabezado}")

df_original = pd.read_csv(archivo_csv, dtype="string", encoding="utf-8-sig",
                          keep_default_na=False, na_filter=False, on_bad_lines="error")
filas_originales = len(df_original)
df_texto = df_original.apply(lambda col: col.str.strip())
marcadores_ausencia = ["", "NA", "N/A", "NULL", "NaN"]
df = df_texto.mask(df_texto.isin(marcadores_ausencia)).copy()
print(f"Lectura: {len(df):,} filas y {len(df.columns)} columnas.")
print("Muestra textual antes de convertir (NA representa ausencia):")
df_original.loc[:4, ["Store", "Date", "Fuel_Price", "CPI", "Unemployment", "MarkDown1"]]
''')
md('''
### Variables y significado

Las unidades no especificadas por la guía se mantienen como están documentadas en la fuente; no se inventan escalas o equivalencias. En particular, CPI es un índice, no un importe monetario.
''')
code(r'''
diccionario = pd.DataFrame([
    ("Store", "Código original de tienda", "Identificador; no es una medida"),
    ("Date", "Semana observada, identificada por su viernes", "Día/mes/año en el archivo"),
    ("Temperature", "Temperatura del entorno de la tienda", "Escala no especificada en la guía"),
    ("Fuel_Price", "Precio del combustible", "US$ por galón, según la guía"),
    ("CPI", "Índice de precios al consumidor", "Índice; base no indicada en la guía"),
    ("Unemployment", "Tasa de desempleo del entorno", "Porcentaje"),
    ("MarkDown1 a MarkDown5", "Medidas de descuentos promocionales", "Categorías; detalle y unidad no especificados en la guía"),
    ("IsHoliday", "Indicador de semana festiva", "Verdadero o falso"),
], columns=["Variable", "Significado", "Unidad / interpretación"])
diccionario
''')
md('''
## 0.4. Convertir tipos sin ocultar errores

Se diferencian los faltantes reconocidos de los textos que no pueden convertirse. Las fechas requieren exactamente `dd/mm/aaaa`; `05/02/2010` significa **5 de febrero de 2010**. Los valores numéricos no finitos y los festivos desconocidos detienen la ejecución.

No se rellena ni se elimina información. Se transforma su representación: tienda a entero, medidas a números, fecha a fecha y festivo a booleano.
''')
code(r'''
medidas = ["Temperature", "Fuel_Price", "CPI", "Unemployment"] + [f"MarkDown{i}" for i in range(1, 6)]
conversiones = []
for columna in ["Store"] + medidas:
    numeros = pd.to_numeric(df[columna], errors="coerce")
    errores = df[columna].notna() & numeros.isna()
    no_finitos = numeros.notna() & ~np.isfinite(numeros.astype(float))
    conversiones.append({"Columna": columna, "Textos inválidos": int(errores.sum()),
                         "No finitos": int(no_finitos.sum())})
    if errores.any() or no_finitos.any():
        raise ValueError(f"Valores numéricos inválidos en {columna}: {df_original.loc[errores | no_finitos, columna].head().tolist()}")
    df[columna] = numeros

if df["Store"].isna().any() or (df["Store"] % 1 != 0).any():
    raise ValueError("Store debe contener códigos enteros sin faltantes.")
df["Store"] = df["Store"].astype("int64")

fechas_validas = df["Date"].str.fullmatch(r"[0-9]{2}/[0-9]{2}/[0-9]{4}", na=False)
if not fechas_validas.all():
    raise ValueError("Existen fechas ausentes o con formato distinto a dd/mm/aaaa.")
df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y", exact=True, errors="raise")

festivo_texto = df["IsHoliday"].str.upper()
if not festivo_texto.isin(["TRUE", "FALSE"]).all():
    raise ValueError("IsHoliday contiene valores ausentes o distintos de TRUE/FALSE.")
df["IsHoliday"] = festivo_texto.map({"TRUE": True, "FALSE": False}).astype(bool)
pd.DataFrame(conversiones)
''')
code(r'''
tipos = pd.DataFrame({"Columna": df.columns, "Tipo preparado": df.dtypes.astype(str).values,
                      "Faltantes": df.isna().sum().values})
tipos
''')
md('''
## 0.5. Verificar fechas y consistencia de tienda-semana

Se comprueban los conteos de la actividad y la unicidad de la combinación `Store`–`Date`. También se revisa que cada tienda tenga todas las semanas, que no existan saltos en el calendario semanal y que `IsHoliday` sea consistente para la misma fecha.

La guía menciona mayo como posible señal de inversión de fechas. **Mayo sí forma parte del histórico válido**; los controles adecuados son el formato explícito, el periodo esperado y el viernes como día de observación.
''')
code(r'''
ejemplos_fechas = pd.DataFrame({"Fecha original": df_original["Date"],
                                "Fecha interpretada": df["Date"].dt.strftime("%Y-%m-%d"),
                                "Día (lunes=0)": df["Date"].dt.dayofweek})
ejemplos_fechas = ejemplos_fechas.drop_duplicates().head(8).reset_index(drop=True)
ejemplos_fechas
''')
code(r'''
fechas_unicas = df["Date"].drop_duplicates().sort_values()
semanas_por_tienda = df.groupby("Store")["Date"].nunique()
duplicados = int(df.duplicated(["Store", "Date"]).sum())
festivos_inconsistentes = int((df.groupby("Date")["IsHoliday"].nunique() > 1).sum())
saltos_no_semanales = int(fechas_unicas.diff().dropna().ne(pd.Timedelta(days=7)).sum())
fuera_viernes = int(df["Date"].dt.dayofweek.ne(4).sum())
controles = pd.DataFrame([
    ("Filas", len(df), 8190),
    ("Columnas", len(df.columns), 12),
    ("Tiendas distintas", df["Store"].nunique(), 45),
    ("Semanas distintas", df["Date"].nunique(), 182),
    ("Primera fecha", df["Date"].min().strftime("%Y-%m-%d"), "2010-02-05"),
    ("Última fecha", df["Date"].max().strftime("%Y-%m-%d"), "2013-07-26"),
    ("Filas con día distinto a viernes", fuera_viernes, 0),
    ("Duplicados adicionales tienda-fecha", duplicados, 0),
    ("Saltos entre semanas distintos de 7 días", saltos_no_semanales, 0),
    ("Tiendas sin las 182 semanas", int(semanas_por_tienda.ne(182).sum()), 0),
    ("Fechas con festivo contradictorio", festivos_inconsistentes, 0),
    ("Filas perdidas durante la preparación", filas_originales - len(df), 0),
    ("Faltantes en Store o Date", int(df[["Store", "Date"]].isna().any(axis=1).sum()), 0),
    ("Códigos de tienda diferentes de 1 a 45", int(set(df["Store"]) != set(range(1, 46))), 0),
], columns=["Control", "Observado", "Esperado"])
controles["Cumple"] = controles["Observado"] == controles["Esperado"]
if not controles["Cumple"].all():
    raise ValueError("Un control estructural falló:\n" + controles.loc[~controles["Cumple"]].to_string(index=False))
controles
''')
md('''
**Interpretación de los controles.** Los conteos comprueban la cobertura esperada; la ausencia de duplicados verifica que una tienda no se contabilice dos veces en una misma semana. La consistencia del festivo permitirá ubicar ese atributo en el calendario durante la Fase 1. Estos controles validan la estructura temporal, pero no demuestran por sí solos la exactitud económica de cada medición.
''')
md('''
## 0.6. Identificar los datos faltantes

El porcentaje usa como denominador las filas originales, no únicamente los valores conocidos. Para las medidas numéricas se cuentan por separado los ceros observados. Un cero registrado es un valor; `NA` expresa que no se dispone de la medición.
''')
code(r'''
calidad_columnas = pd.DataFrame({
    "Columna": df.columns,
    "Filas": len(df),
    "Con dato": df.notna().sum().values,
    "Faltantes": df.isna().sum().values,
    "% faltante": (df.isna().mean() * 100).round(2).values,
    "Ceros observados (solo numéricas)": [int(df[c].eq(0).sum()) if c in medidas else None for c in df.columns],
})
calidad_columnas
''')
md('''
### Distribución temporal y diferencias entre tiendas

Se calculan tablas por año y mes para identificar cuándo se concentra la ausencia. Las ventanas muestran la primera y última fecha con dato y sin dato; esas dos fechas no implican que todo el intervalo intermedio esté vacío. Para comprobar la continuidad se usa el detalle mensual y semanal del conjunto.

Las tablas completas se guardan como CSV. En el notebook se muestran los resúmenes necesarios para leer el hallazgo sin desplegar cientos de filas.
''')
code(r'''
columnas_con_nulos = df.columns[df.isna().any()].tolist()
anuales, mensuales, por_tienda, ventanas = [], [], [], []
for columna in columnas_con_nulos:
    ausencia = df[columna].isna()
    for periodo, mascara in [("Año", df["Date"].dt.year), ("Mes", df["Date"].dt.to_period("M").astype(str))]:
        tabla = pd.DataFrame({periodo: mascara, "Faltantes": ausencia.astype(int)}).groupby(periodo)["Faltantes"].agg(["size", "sum"]).reset_index()
        tabla.columns = [periodo, "Filas", "Faltantes"]
        tabla.insert(1, "Columna", columna)
        tabla["% faltante"] = (100 * tabla["Faltantes"] / tabla["Filas"]).round(2)
        (anuales if periodo == "Año" else mensuales).append(tabla)
    tabla_tienda = pd.DataFrame({"Store": df["Store"], "Faltantes": ausencia.astype(int)}).groupby("Store")["Faltantes"].agg(["size", "sum"]).reset_index()
    tabla_tienda.columns = ["Store", "Filas", "Faltantes"]
    tabla_tienda.insert(1, "Columna", columna)
    tabla_tienda["% faltante"] = (100 * tabla_tienda["Faltantes"] / tabla_tienda["Filas"]).round(2)
    por_tienda.append(tabla_tienda)
    ventanas.append({"Columna": columna,
        "Primer dato válido": df.loc[~ausencia, "Date"].min().strftime("%Y-%m-%d"),
        "Último dato válido": df.loc[~ausencia, "Date"].max().strftime("%Y-%m-%d"),
        "Primer faltante": df.loc[ausencia, "Date"].min().strftime("%Y-%m-%d"),
        "Último faltante": df.loc[ausencia, "Date"].max().strftime("%Y-%m-%d"),
        "Semanas con algún faltante": int(df.loc[ausencia, "Date"].nunique())})

faltantes_por_ano = pd.concat(anuales, ignore_index=True)
faltantes_por_mes = pd.concat(mensuales, ignore_index=True)
faltantes_por_tienda = pd.concat(por_tienda, ignore_index=True)
ventanas_faltantes = pd.DataFrame(ventanas)
print("Número de faltantes por año (2010 y 2013 son años parciales):")
faltantes_por_ano.pivot(index="Columna", columns="Año", values="Faltantes")
''')
code(r'''
ventanas_faltantes
''')
code(r'''
print("Detalle de los indicadores macroeconómicos en los últimos meses:")
faltantes_por_mes.loc[(faltantes_por_mes["Columna"].isin(["CPI", "Unemployment"])) &
                     (faltantes_por_mes["Mes"] >= "2013-03")].reset_index(drop=True)
''')
code(r'''
variacion_tiendas = faltantes_por_tienda.groupby("Columna").agg(
    minimo_faltantes_por_tienda=("Faltantes", "min"),
    maximo_faltantes_por_tienda=("Faltantes", "max"),
    tiendas_con_faltantes=("Faltantes", lambda serie: int(serie.gt(0).sum())),
).reset_index()
variacion_tiendas
''')
md('''
### Lectura de los hallazgos

La siguiente explicación se calcula desde los datos para mantenerla alineada con las tablas al volver a ejecutar el notebook. Se describe la ausencia observada; el archivo no permite establecer por sí solo su causa administrativa.
''')
code(r'''
for columna in ["CPI", "Unemployment"]:
    mascara = df[columna].isna()
    print(f"{columna}: {int(mascara.sum()):,} faltantes ({100 * mascara.mean():.2f} %). "
          f"Se observan entre {df.loc[mascara, 'Date'].min():%d/%m/%Y} y {df.loc[mascara, 'Date'].max():%d/%m/%Y}, "
          f"en {df.loc[mascara, 'Date'].nunique()} semanas y {df.loc[mascara, 'Store'].nunique()} tiendas.\n")

promociones = [f"MarkDown{i}" for i in range(1, 6)]
primer_dato_promociones = df.loc[df[promociones].notna().any(axis=1), "Date"].min()
previo = df["Date"] < primer_dato_promociones
print(f"Promociones: el primer dato observado de alguna categoría aparece el {primer_dato_promociones:%d/%m/%Y}. "
      f"En las {int(previo.sum()):,} filas anteriores faltan las cinco categorías. "
      "También hay faltantes posteriores en algunas categorías; su magnitud depende de la tienda. "
      "La ausencia anterior al inicio no demuestra que no existieran promociones.\n")

print(f"Combustible: {int(df['Fuel_Price'].isna().sum())} faltantes. "
      "No requiere imputación para construir después la serie semanal.\n")
filas_completas = int(df.notna().all(axis=1).sum())
print(f"Eliminar filas con cualquier faltante dejaría {filas_completas:,} de {len(df):,} filas "
      f"y retiraría {len(df) - filas_completas:,}. Este cálculo ilustra el impacto; no se elimina ninguna fila.")
''')
md('''
## 0.7. Decisión sobre los faltantes y límites del diagnóstico

**Decisión de esta fase:** conservar todas las filas y representar la ausencia como nulo, sin sustituirla por cero, interpolarla ni arrastrar el último valor. Se mantiene separada la copia textual original de la tabla con tipos preparados. Esta política corresponde al plan aprobado.

En las promociones, rellenar con cero afirmaría que el descuento fue nulo, algo que la fuente no prueba. En CPI y desempleo, prolongar el último valor introduciría el supuesto de que el indicador se mantuvo constante. Conservar el nulo evita presentar ese supuesto como una medición.

En las fases siguientes, cualquier resumen de variables incompletas deberá informar su cobertura y usar solo las observaciones válidas pertinentes. Una suma de un periodo sin observaciones debe continuar ausente; no debe aparecer como cero. Las decisiones concretas de agregación se revisarán al planificar la Fase 1. La variable de combustible está completa, de modo que estos faltantes no obligan a eliminar semanas de su serie.

Este diagnóstico verifica la estructura y documenta la disponibilidad. No identifica la causa de los faltantes ni garantiza que sean aleatorios. Tampoco valida todavía las relaciones de una base dimensional: esa base se construirá en la fase siguiente.
''')
md('''
## 0.8. Guardar evidencias de la fase

Los CSV de salida usan UTF-8 con BOM para facilitar su lectura en Excel. Los porcentajes se guardan en escala 0–100. El resumen JSON conserva los controles, las versiones y la huella del archivo original. Estos archivos son evidencias del diagnóstico, no un reemplazo del CSV fuente.
''')
code(r'''
tablas_salida = {
    "controles": controles,
    "tipos_preparados": tipos,
    "ejemplos_fechas": ejemplos_fechas,
    "calidad_columnas": calidad_columnas,
    "faltantes_por_ano": faltantes_por_ano,
    "faltantes_por_mes": faltantes_por_mes,
    "faltantes_por_tienda": faltantes_por_tienda,
    "ventanas_faltantes": ventanas_faltantes,
    "variacion_faltantes_tiendas": variacion_tiendas,
}
for nombre, tabla in tablas_salida.items():
    tabla.to_csv(carpeta_salidas / f"{nombre}.csv", index=False, encoding="utf-8-sig")

hash_salida = hashlib.sha256(archivo_csv.read_bytes()).hexdigest()
if hash_salida != hash_entrada:
    raise RuntimeError("El archivo original cambió durante la ejecución.")
resumen_fase0 = {
    "fase": 0, "modo_carga": MODO_CARGA, "archivo_fuente": archivo_csv.name,
    "sha256_original": hash_entrada, "original_sin_cambios": hash_salida == hash_entrada,
    "versiones": {"python": platform.python_version(), "pandas": pd.__version__, "numpy": np.__version__},
    "filas": len(df), "columnas": len(df.columns), "tiendas": int(df["Store"].nunique()),
    "semanas": int(df["Date"].nunique()), "fecha_minima": df["Date"].min().strftime("%Y-%m-%d"),
    "fecha_maxima": df["Date"].max().strftime("%Y-%m-%d"), "duplicados_tienda_fecha": duplicados,
    "todos_viernes": fuera_viernes == 0, "festivos_inconsistentes": festivos_inconsistentes,
    "faltantes_por_columna": {c: int(df[c].isna().sum()) for c in df.columns},
    "filas_completas_solo_diagnostico": filas_completas,
    "politica_nulos": "Conservar filas y nulos; sin imputar, rellenar ni eliminar registros.",
    "controles": json.loads(controles.to_json(orient="records", force_ascii=False)),
    "verificacion_personal_estudiante": "Pendiente; no equivale a los controles automáticos del asistente.",
}
(carpeta_salidas / "resumen_fase_0.json").write_text(json.dumps(resumen_fase0, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Se guardaron {len(tablas_salida)} tablas y un resumen en: {carpeta_salidas}")
print("CSV original sin modificaciones:", hash_salida == hash_entrada)
print("Fase 0 ejecutada. Pendiente: revisión personal del estudiante. Fase 1 no iniciada.")
''')
md('''
## 0.9. Revisión personal antes de continuar

Comprueba en las salidas y en el CSV los siguientes puntos. Después comunica en el chat lo que verificaste para incorporarlo a la bitácora; no basta con que el asistente indique que los controles cumplieron.

| Punto | Evidencia que debes contrastar | Estado del estudiante |
|---|---|---|
| Fecha | `05/02/2010` se interpreta como 5 de febrero; las observaciones son viernes | Pendiente |
| Cobertura | 8.190 filas, 45 tiendas y 182 semanas; primera y última fecha | Pendiente |
| Nulos | Seleccionar una columna y comprobar su conteo y periodo de ausencia | Pendiente |
| Tratamiento | Revisar la justificación de conservar los nulos y todas las filas | Pendiente |

**Cierre:** la Fase 0 está ejecutada y disponible para revisión. La Fase 1 requiere un plan nuevo y aprobación independiente. No se ha construido aún `bi.duckdb` o `bi.db`.
''')
md('''
## Secciones que se completarán en las próximas fases

Modelo estrella y decisión de arquitectura (Fase 1); simulación y presupuesto (Fase 2); dos gráficos y criterios de selección (Fase 3); resumen del pitch (Fase 4); metacognición (Fase 5). No se adelantan sus resultados.

### Comprobación de comprensión individual

Espacio reservado para las cinco respuestas individuales de la guía: aditividad, lectura de la distribución, cambio de supuesto, semilla y detección de un error de visualización. Se completará por el estudiante, con su nombre y las cifras de su propio proyecto, siguiendo la indicación de responder sin IA.

### Fuentes y entrega

- Guía suministrada: *Actividad Práctica Módulo 5: Modelado Dimensional, Simulación y Minimalismo para el iPad del CFO*, páginas 1–4 para proceso y entregables, y páginas 4–5 para la rúbrica.
- Diapositivas suministradas: `Modulo5_SistemasInformacion_v3.pdf`, especialmente diapositivas 8 y 149 para unidad de observación y controles de Fase 0.
- Datos: `U4_sales_forecasting_train.csv`, archivo original conservado en esta carpeta.
- Referencia de acceso: `Taller 4/Unidad_4.ipynb`, pasos 1–2 y alternativa local; adaptados al archivo de este taller.

El enlace público de lectura a la carpeta del proyecto se incorporará al preparar la entrega final. La aprobación de la Fase 0 está documentada en el registro del chat; la captura del plan aprobado sigue pendiente de incorporación a las evidencias de entrega.
''')

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "file_extension": ".py", "mimetype": "text/x-python", "pygments_lexer": "ipython3"},
        "colab": {"provenance": []},
        "taller5": {"fase": 0, "estado": "Ejecutar y revisar", "asistente": "Codex (basado en GPT-6; variante no expuesta)"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
destino = BASE / "Taller_5.ipynb"
if destino.exists() and "--reconstruir" not in sys.argv:
    raise FileExistsError("El notebook ya existe: edítalo sin sobrescribir cambios del estudiante.")
destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Creado {destino.name}: {len(cells)} celdas.")
