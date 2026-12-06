"""Añade la Fase 2 aprobada conservando el informe acumulado."""
from pathlib import Path
import json
import textwrap

base = Path(__file__).resolve().parents[1]
archivo = base / "Taller_5.ipynb"
nb = json.loads(archivo.read_text(encoding="utf-8"))
if any(c["id"] == "fase2-000" for c in nb["cells"]):
    raise RuntimeError("La Fase 2 ya existe; editar sin duplicarla.")
nuevas = []


def celda(tipo, texto):
    c = {"cell_type": tipo, "id": f"fase2-{len(nuevas):03d}", "metadata": {},
         "source": textwrap.dedent(texto).strip().splitlines(keepends=True)}
    if tipo == "code":
        c.update(execution_count=None, outputs=[])
    nuevas.append(c)


def md(texto):
    celda("markdown", texto)


def code(texto):
    celda("code", texto)


md('''
## Fase 2 — Presupuesto de combustible con simulación Monte Carlo

**Aprobación expresa del estudiante, 6 de diciembre de 2026:** «Apruebo el plan de la Fase 2. Ejecuta la simulación con la semilla 20261206, amplía el notebook, actualiza el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 3».

Se conserva el [plan aprobado](plan_fase_2.md). Las Fases 0 y 1 están cerradas por el estudiante. Esta fase utiliza el modelo estrella y no modifica la política de calidad: todas las observaciones y nulos se conservan; no se estiman CPI o desempleo ni se alteran MarkDown.

El objetivo es comparar una regla de presupuesto con precio constante frente a escenarios de variación del combustible y recomendar una cifra con su riesgo. Se simulan 52 semanas posteriores al último registro del ejercicio, no se utilizan precios actuales del mercado. Los gráficos finales se abordarán en Fase 3.
''')
md('''
### 2.1. Parámetros, unidades y controles

Los 50.000 galones semanales corresponden a **toda la flota**, no a cada tienda. El precio es US$ por galón y el costo resultante es US$ anuales. P0 será el último promedio semanal de las tiendas, no la última fila del CSV.

Se utiliza un generador local PCG64 con semilla explícita. La semilla permite repetir el experimento dentro del mismo entorno; no hace que el futuro sea conocido. Cada escenario representa un año simulado de 52 semanas, sin una semana adicional para P0.
''')
code(r'''
CONSUMO_SEMANAL = 50_000.0
HORIZONTE = 52
N_ESCENARIOS = 10_000
SEMILLA = 20261206
METODO_PERCENTIL = "linear"
salidas_fase2 = carpeta_datos / "salidas" / "fase_2"
salidas_fase2.mkdir(parents=True, exist_ok=True)
controles_simulacion = []

def controlar_fase2(nombre, observado, esperado):
    cumple = bool(observado == esperado)
    controles_simulacion.append({"Control": nombre, "Observado": observado, "Esperado": esperado, "Cumple": cumple})
    if not cumple:
        raise AssertionError(f"{nombre}: observado {observado}; esperado {esperado}.")

def numero_es(valor, decimales=2):
    return format(float(valor), f",.{decimales}f").translate(str.maketrans({",": ".", ".": ","}))

controlar_fase2("Escenarios al menos 10.000", N_ESCENARIOS >= 10000, True)
controlar_fase2("Horizonte requerido", HORIZONTE, 52)
controlar_fase2("Consumo de la flota requerido", CONSUMO_SEMANAL, 50000.0)
parametros_fase2 = pd.DataFrame([
    ("Escenarios", N_ESCENARIOS, "años simulados"),
    ("Horizonte", HORIZONTE, "semanas futuras"),
    ("Consumo semanal", CONSUMO_SEMANAL, "galones, total de la flota"),
    ("Semilla", SEMILLA, "PCG64"),
], columns=["Parámetro", "Valor", "Unidad / criterio"])
parametros_fase2
''')
md('''
### 2.2. Serie semanal desde el modelo estrella

La consulta une las claves de los hechos con las dimensiones, agrupa por fecha y conserva el número de precios y tiendas. Se usa un promedio simple porque no hay datos de consumo por zona para construir ponderaciones. La serie se contrasta con la calculada desde la tabla preparada del CSV.

La huella de `bi.db` se toma al iniciar esta sección y se compara al terminarla. La Fase 1 puede reconstruir la instantánea al ejecutar el cuaderno completo; **la sección de simulación solo lee la base**.
''')
code(r'''
hash_bd_antes_f2 = hashlib.sha256(ruta_bd.read_bytes()).hexdigest()
consulta_combustible = """SELECT c.fecha AS Fecha,
    AVG(f.Fuel_Price) AS Precio_promedio_USD_galon,
    COUNT(*) AS Filas,COUNT(f.Fuel_Price) AS Precios_validos,
    COUNT(DISTINCT t.store_id) AS Tiendas
    FROM Fact_Macro_Tienda f JOIN Dim_Calendario c USING(fecha_key)
    JOIN Dim_Tienda t USING(tienda_sk)
    GROUP BY c.fecha ORDER BY c.fecha"""
with closing(sqlite3.connect(ruta_bd.as_uri() + "?mode=ro", uri=True)) as lectura:
    serie_combustible = pd.read_sql_query(consulta_combustible, lectura)
serie_combustible["Fecha"] = pd.to_datetime(serie_combustible["Fecha"], format="%Y-%m-%d")
precios_historicos = serie_combustible["Precio_promedio_USD_galon"].to_numpy(dtype=float)
controlar_fase2("Fechas semanales históricas", len(serie_combustible), 182)
controlar_fase2("Semanas sin 45 filas/precios/tiendas", int(serie_combustible[["Filas", "Precios_validos", "Tiendas"]].ne(45).any(axis=1).sum()), 0)
controlar_fase2("Saltos históricos distintos de 7 días", int(serie_combustible["Fecha"].diff().dropna().ne(pd.Timedelta(days=7)).sum()), 0)
controlar_fase2("Precios históricos positivos y finitos", bool(np.isfinite(precios_historicos).all() and (precios_historicos > 0).all()), True)
controlar_fase2("Primera fecha histórica", serie_combustible["Fecha"].iloc[0].strftime("%Y-%m-%d"), "2010-02-05")
controlar_fase2("Última fecha histórica", serie_combustible["Fecha"].iloc[-1].strftime("%Y-%m-%d"), "2013-07-26")
serie_origen = df.groupby("Date")["Fuel_Price"].mean().sort_index()
controlar_fase2("Fechas iguales a las del CSV", bool(np.array_equal(serie_origen.index.to_numpy(), serie_combustible["Fecha"].to_numpy())), True)
controlar_fase2("Precios semanales iguales al CSV (tolerancia 1e-12)", bool(np.allclose(precios_historicos, serie_origen.to_numpy(dtype=float), rtol=0, atol=1e-12)), True)
print("Primeras y últimas tres semanas del histórico:")
pd.concat([serie_combustible.head(3), serie_combustible.tail(3)], ignore_index=True)
''')
md('''
### 2.3. Distribución de los cambios semanales

Se calcula el cambio relativo `P_t / P_(t-1) - 1`, usando precios ordenados. La primera semana no tiene un precio anterior dentro del archivo; solo queda excluida de la serie de cambios, sin eliminarla del histórico. Se conservan cambios positivos y negativos y no se ajusta una distribución normal.

Los cálculos usan decimales: 0,02 equivale a 2 %. La desviación muestral usa `ddof=1`. Las estadísticas describen 181 cambios; no deben confundirse con la dispersión de los 182 niveles de precio ni con diferencias entre tiendas.
''')
code(r'''
cambios_historicos = precios_historicos[1:] / precios_historicos[:-1] - 1.0
cambios_semanales = pd.DataFrame({
    "Fecha_anterior": serie_combustible["Fecha"].iloc[:-1].to_numpy(),
    "Fecha": serie_combustible["Fecha"].iloc[1:].to_numpy(),
    "Cambio_decimal": cambios_historicos,
    "Cambio_pct": cambios_historicos * 100,
})
controlar_fase2("Cambios históricos", len(cambios_historicos), 181)
controlar_fase2("Cambios finitos y mayores que -100 %", bool(np.isfinite(cambios_historicos).all() and (cambios_historicos > -1).all()), True)
estadisticas_cambios = {
    "promedio": float(np.mean(cambios_historicos)),
    "desviacion_muestral": float(np.std(cambios_historicos, ddof=1)),
    "minimo": float(np.min(cambios_historicos)),
    "maximo": float(np.max(cambios_historicos)),
}
tabla_cambios = pd.DataFrame([{"Estadístico": nombre, "Cambio_decimal": valor, "Porcentaje": valor * 100}
                             for nombre, valor in estadisticas_cambios.items()])
tabla_cambios
''')
code(r'''
print("Muestra de cambios y las semanas a las que corresponden:")
cambios_semanales.head(6)
''')
md('''
### 2.4. Precio inicial y presupuesto ingenuo

El último promedio semanal P0 se mantiene constante en el presupuesto ingenuo. Se multiplica por el consumo de la flota y las 52 semanas. Este es el punto de comparación, no el resultado de una simulación.
''')
code(r'''
P0 = float(precios_historicos[-1])
fecha_referencia = serie_combustible["Fecha"].iloc[-1]
presupuesto_ingenuo = P0 * CONSUMO_SEMANAL * HORIZONTE
tabla_presupuesto_ingenuo = pd.DataFrame([
    ("Fecha del último precio", fecha_referencia.strftime("%d/%m/%Y")),
    ("Precio inicial P0 (US$/galón)", numero_es(P0, 9)),
    ("Consumo anual (galones)", numero_es(CONSUMO_SEMANAL * HORIZONTE, 0)),
    ("Presupuesto ingenuo (US$)", numero_es(presupuesto_ingenuo, 2)),
], columns=["Concepto", "Valor de presentación"])
tabla_presupuesto_ingenuo
''')
md('''
### 2.5. Remuestreo y acumulación de las trayectorias

Cada escenario selecciona 52 cambios de los 181 conocidos, independientemente y con reemplazo. El mismo cambio histórico puede aparecer varias veces. Cada precio se obtiene multiplicando el anterior por `1 + cambio`, por lo que una trayectoria conserva el efecto acumulado de sus variaciones.

P0 no se incluye como semana de gasto. La primera columna corresponde al precio después de aplicar el primer cambio; la última, después del cambio 52. El costo anual suma esos 52 precios y multiplica por 50.000 galones. La función utiliza su propio generador, de modo que su repetición no depende de números aleatorios consumidos por otras celdas.
''')
code(r'''
def simular_combustible(precio_inicial, cambios, consumo, n_escenarios, semanas, semilla):
    generador = np.random.Generator(np.random.PCG64(semilla))
    indices = generador.integers(0, len(cambios), size=(n_escenarios, semanas), dtype=np.int64)
    factores = 1.0 + np.asarray(cambios, dtype=float)[indices]
    precios = float(precio_inicial) * np.cumprod(factores, axis=1)
    costos = precios.sum(axis=1) * float(consumo)
    return indices, precios, costos

indices_bootstrap, precios_simulados, costos_anuales = simular_combustible(
    P0, cambios_historicos, CONSUMO_SEMANAL, N_ESCENARIOS, HORIZONTE, SEMILLA)
controlar_fase2("Escenarios generados", precios_simulados.shape[0], N_ESCENARIOS)
controlar_fase2("Semanas futuras por escenario", precios_simulados.shape[1], HORIZONTE)
controlar_fase2("Costos anuales generados", len(costos_anuales), N_ESCENARIOS)
controlar_fase2("Índices pertenecen al histórico", bool((indices_bootstrap >= 0).all() and (indices_bootstrap < len(cambios_historicos)).all()), True)
controlar_fase2("Precios simulados positivos y finitos", bool(np.isfinite(precios_simulados).all() and (precios_simulados > 0).all()), True)
controlar_fase2("Costos positivos y finitos", bool(np.isfinite(costos_anuales).all() and (costos_anuales > 0).all()), True)
tabla_costos = pd.DataFrame({"Escenario": np.arange(1, N_ESCENARIOS + 1), "Costo_anual_USD": costos_anuales})
muestra_escenarios = pd.DataFrame({
    "Escenario": np.arange(1, 6),
    "Precio_semana_1_USD_galon": precios_simulados[:5, 0],
    "Precio_semana_52_USD_galon": precios_simulados[:5, -1],
    "Costo_anual_USD": costos_anuales[:5],
})
muestra_escenarios
''')
md('''
### 2.6. Distribución del costo y cobertura de presupuesto

Se reportan P5, P50 y P95, junto con P90 para la decisión. P50 es la mediana; no es necesariamente igual al promedio. P90 es un umbral de costo cubierto por aproximadamente 90 % de los escenarios. Los percentiles usan interpolación lineal entre posiciones ordenadas.

La probabilidad de sobrecosto cuenta costos **estrictamente mayores** al presupuesto ingenuo. Se recomienda P90 redondeado **hacia arriba al dólar entero**, informando el incremento menor a un dólar y recalculando su cobertura empírica. Los cálculos previos conservan su precisión completa.
''')
code(r'''
p5, p50, p90, p95 = [float(v) for v in np.percentile(costos_anuales, [5, 50, 90, 95], method=METODO_PERCENTIL)]
costo_promedio = float(np.mean(costos_anuales))
prob_sobrecosto_ingenuo = float(np.mean(costos_anuales > presupuesto_ingenuo))
presupuesto_recomendado = float(np.ceil(p90))
incremento_redondeo = presupuesto_recomendado - p90
cobertura_p90 = float(np.mean(costos_anuales <= p90))
cobertura_recomendado = float(np.mean(costos_anuales <= presupuesto_recomendado))
prob_sobrecosto_recomendado = float(np.mean(costos_anuales > presupuesto_recomendado))

controlar_fase2("Percentiles ordenados", p5 <= p50 <= p90 <= p95, True)
controlar_fase2("Probabilidades en [0,1]", all(0 <= v <= 1 for v in [prob_sobrecosto_ingenuo, cobertura_p90, cobertura_recomendado, prob_sobrecosto_recomendado]), True)
controlar_fase2("Cobertura empírica recomendada al menos 90 %", cobertura_recomendado >= 0.90, True)
controlar_fase2("Redondeo hacia arriba menor a un dólar", 0 <= incremento_redondeo < 1, True)
metricas_simulacion = pd.DataFrame([
    ("Presupuesto ingenuo", presupuesto_ingenuo, "US$"),
    ("Costo anual promedio", costo_promedio, "US$"),
    ("P5", p5, "US$"), ("P50 / mediana", p50, "US$"),
    ("P90", p90, "US$"), ("P95", p95, "US$"),
    ("Presupuesto recomendado", presupuesto_recomendado, "US$"),
    ("Probabilidad de superar el presupuesto ingenuo", prob_sobrecosto_ingenuo * 100, "%"),
    ("Cobertura del presupuesto recomendado", cobertura_recomendado * 100, "%"),
    ("Probabilidad de superar el recomendado", prob_sobrecosto_recomendado * 100, "%"),
], columns=["Indicador", "Valor", "Unidad"])
metricas_presentacion = metricas_simulacion.copy()
metricas_presentacion["Valor"] = metricas_presentacion["Valor"].map(lambda v: numero_es(v, 2))
metricas_presentacion
''')
md('''
### 2.7. Comprobación de fórmula y repetibilidad

Se recalculan tres escenarios mediante un bucle independiente: cada semana actualiza el precio y agrega su gasto, sin sumar P0. Se admite una diferencia absoluta máxima de una millonésima de US$ por la representación de coma flotante; no se usa esa tolerancia para conteos.

Una prueba separada con cambios cero debe producir exactamente el presupuesto ingenuo dentro de esa tolerancia. Después se repite la simulación real con la misma semilla y se exige igualdad de índices, precios y costos. Las pruebas no cambian la semilla ni las trayectorias que se entregan.
''')
code(r'''
recalculos = []
for indice in [0, N_ESCENARIOS // 2, N_ESCENARIOS - 1]:
    precio = P0
    costo = 0.0
    for posicion_cambio in indices_bootstrap[indice]:
        precio *= 1.0 + float(cambios_historicos[posicion_cambio])
        costo += precio * CONSUMO_SEMANAL
    recalculos.append({"Escenario": indice + 1, "Costo_bucle_USD": costo,
                       "Costo_vectorizado_USD": float(costos_anuales[indice]),
                       "Diferencia_absoluta_USD": abs(costo - float(costos_anuales[indice]))})
recalculos_independientes = pd.DataFrame(recalculos)
controlar_fase2("Tres trayectorias verificadas por bucle (tolerancia 1e-6 US$)", bool(recalculos_independientes["Diferencia_absoluta_USD"].le(1e-6).all()), True)
_, _, costos_cero = simular_combustible(P0, np.zeros_like(cambios_historicos), CONSUMO_SEMANAL, 3, HORIZONTE, SEMILLA)
controlar_fase2("Cambios cero reproducen el presupuesto ingenuo", bool(np.allclose(costos_cero, presupuesto_ingenuo, rtol=0, atol=1e-6)), True)
indices_repetidos, precios_repetidos, costos_repetidos = simular_combustible(
    P0, cambios_historicos, CONSUMO_SEMANAL, N_ESCENARIOS, HORIZONTE, SEMILLA)
controlar_fase2("Repetición exacta de índices", bool(np.array_equal(indices_bootstrap, indices_repetidos)), True)
controlar_fase2("Repetición exacta de precios", bool(np.array_equal(precios_simulados, precios_repetidos)), True)
controlar_fase2("Repetición exacta de costos", bool(np.array_equal(costos_anuales, costos_repetidos)), True)
del indices_repetidos, precios_repetidos, costos_repetidos
controlar_fase2("Base SQLite sin cambios durante la simulación", hashlib.sha256(ruta_bd.read_bytes()).hexdigest(), hash_bd_antes_f2)
controlar_fase2("CSV original sin cambios", hashlib.sha256(archivo_csv.read_bytes()).hexdigest(), hash_entrada)
recalculos_independientes
''')
code(r'''
tabla_controles_fase2 = pd.DataFrame(controles_simulacion)
tabla_controles_fase2
''')
md('''
### 2.8. Recomendación de presupuesto y lectura de riesgo

La siguiente explicación utiliza los resultados calculados, de modo que se actualiza cuando cambia un parámetro y se vuelve a ejecutar el notebook. La recomendación corresponde a la distribución simulada bajo sus supuestos, no a una garantía de precios reales.
''')
code(r'''
print(f"Para el escenario del ejercicio, recomiendo un presupuesto anual de US$ {numero_es(presupuesto_recomendado)} "
      f"para la flota. Proviene del P90 de US$ {numero_es(p90)}, redondeado hacia arriba al dólar entero "
      f"(incremento de US$ {numero_es(incremento_redondeo, 6)}). "
      f"El importe cubre el {numero_es(cobertura_recomendado * 100)} % de los años simulados.\n")
print(f"Bajo estos supuestos, en aproximadamente uno de cada diez años simulados el gasto superaría "
      f"ese presupuesto: la frecuencia observada de sobrecosto es {numero_es(prob_sobrecosto_recomendado * 100)} %.\n")
print(f"El presupuesto ingenuo de US$ {numero_es(presupuesto_ingenuo)} se supera en "
      f"{int(np.count_nonzero(costos_anuales > presupuesto_ingenuo)):,} de {N_ESCENARIOS:,} escenarios "
      f"({numero_es(prob_sobrecosto_ingenuo * 100)} %). "
      f"La recomendación agrega US$ {numero_es(presupuesto_recomendado - presupuesto_ingenuo)} "
      "respecto de esa referencia para reducir la frecuencia de quedarse corto.\n")
print(f"Los 181 cambios históricos tienen un promedio semanal de {numero_es(estadisticas_cambios['promedio'] * 100, 6)} %. "
      "El remuestreo utiliza ese historial completo, por lo que su tendencia y dispersión influyen en la distribución simulada.")
''')
md('''
### 2.9. Supuestos que pueden fallar

**Representatividad del histórico.** Se supone que los cambios de 2010–2013 siguen siendo una referencia pertinente para el año simulado. Un cambio de régimen, shock de oferta o política de precios distinto puede desplazar la distribución; en ese caso la cobertura estimada del presupuesto dejaría de describir adecuadamente el riesgo.

**Independencia y estabilidad de los cambios.** Se remuestrea sin conservar automáticamente rachas, estacionalidad o correlación temporal. No hay reversión a la media ni cota de precios adicional; imponerlas constituiría otro modelo. La capitalización acumula las variaciones seleccionadas, incluidas secuencias de aumentos o caídas.

**Consumo fijo y precio representativo.** Se consumen 50.000 galones cada semana. Cambios de rutas, actividad o eficiencia alterarían el costo aunque el precio simulado fuera correcto. El promedio simple de tiendas aproxima el precio de la flota; sin ponderaciones de compra no representa necesariamente su costo efectivo por zona.

Estas limitaciones se comunican junto con la cifra recomendada. No se cambió el periodo histórico ni se imputaron otras variables. La comprobación individual sobre un año estable, la semilla u otros temas continúa reservada para la respuesta personal del estudiante.
''')
md('''
### 2.10. Guardar salidas reproducibles

El archivo comprimido conserva precios, costos, cambios históricos e índices de muestreo. Los índices usan base cero: 0 identifica el primer cambio de `cambios_semanales.csv`. Una fila representa un escenario y sus 52 columnas corresponden a semanas futuras 1–52. Las muestras no sustituyen las trayectorias completas.

Para leerlo desde Python: `datos = np.load(salidas_fase2 / "trayectorias_combustible.npz", allow_pickle=False)`; los precios están en `datos["precios_USD_galon"]` y los índices en `datos["indices_bootstrap"]`. Los costos y métricas CSV conservan precisión numérica; los porcentajes de la tabla de métricas están en escala 0–100, mientras las probabilidades del JSON están en escala 0–1.
''')
code(r'''
serie_combustible.to_csv(salidas_fase2 / "serie_combustible_semanal.csv", index=False, encoding="utf-8-sig", date_format="%Y-%m-%d")
cambios_semanales.to_csv(salidas_fase2 / "cambios_semanales.csv", index=False, encoding="utf-8-sig", date_format="%Y-%m-%d")
tabla_costos.to_csv(salidas_fase2 / "costos_anuales.csv", index=False, encoding="utf-8-sig")
metricas_simulacion.to_csv(salidas_fase2 / "metricas_simulacion.csv", index=False, encoding="utf-8-sig")
tabla_cambios.to_csv(salidas_fase2 / "estadisticas_cambios.csv", index=False, encoding="utf-8-sig")
tabla_controles_fase2.to_csv(salidas_fase2 / "controles_simulacion.csv", index=False, encoding="utf-8-sig")
muestra_escenarios.to_csv(salidas_fase2 / "muestra_escenarios.csv", index=False, encoding="utf-8-sig")
recalculos_independientes.to_csv(salidas_fase2 / "recalculos_independientes.csv", index=False, encoding="utf-8-sig")
(salidas_fase2 / "serie_combustible.sql").write_text(consulta_combustible + ";\n", encoding="utf-8")
np.savez_compressed(salidas_fase2 / "trayectorias_combustible.npz",
    precios_USD_galon=precios_simulados, costos_USD=costos_anuales,
    cambios_historicos=cambios_historicos, indices_bootstrap=indices_bootstrap.astype(np.int16),
    precio_inicial_USD_galon=np.array(P0), consumo_semanal_galones=np.array(CONSUMO_SEMANAL),
    semilla=np.array(SEMILLA, dtype=np.int64))
resumen_fase2 = {
    "fase": 2, "fuente": "bi.db", "semilla": SEMILLA, "generador": "PCG64",
    "versiones": {"python": platform.python_version(), "numpy": np.__version__, "pandas": pd.__version__, "sqlite": sqlite3.sqlite_version},
    "escenarios": N_ESCENARIOS, "semanas_futuras": HORIZONTE, "consumo_semanal_galones_flota": CONSUMO_SEMANAL,
    "semanas_historicas": len(serie_combustible), "cambios_historicos": len(cambios_historicos),
    "fecha_precio_inicial": fecha_referencia.strftime("%Y-%m-%d"), "precio_inicial_USD_galon": P0,
    "estadisticas_cambios_decimales": estadisticas_cambios, "presupuesto_ingenuo_USD": presupuesto_ingenuo,
    "costo_promedio_USD": costo_promedio, "P5_USD": p5, "P50_USD": p50, "P90_USD": p90, "P95_USD": p95,
    "metodo_percentil": METODO_PERCENTIL, "probabilidad_superar_ingenuo": prob_sobrecosto_ingenuo,
    "presupuesto_recomendado_USD": presupuesto_recomendado, "regla_redondeo": "P90 hacia arriba al dólar entero",
    "incremento_redondeo_USD": incremento_redondeo, "cobertura_P90": cobertura_p90,
    "cobertura_recomendado": cobertura_recomendado, "probabilidad_superar_recomendado": prob_sobrecosto_recomendado,
    "controles_cumplidos": int(tabla_controles_fase2["Cumple"].sum()), "controles_totales": len(tabla_controles_fase2),
    "sha256_csv_original": hash_entrada, "sha256_base_antes_simular": hash_bd_antes_f2,
    "base_sin_cambios_al_simular": hashlib.sha256(ruta_bd.read_bytes()).hexdigest() == hash_bd_antes_f2,
    "supuestos": ["Historial representativo", "Cambios independientes con distribución estable",
                  "Consumo semanal fijo", "Promedio simple de tiendas representativo", "Sin reversión a la media ni límites adicionales"],
    "verificacion_personal_fase2": "Pendiente del estudiante; Fase 3 no iniciada.",
}
(salidas_fase2 / "resumen_simulacion.json").write_text(json.dumps(resumen_fase2, ensure_ascii=False, indent=2), encoding="utf-8")
ESTADO_INFORME = "Fases 0 y 1 cerradas; Fase 2 ejecutada, pendiente de verificación del estudiante; Fase 3 no iniciada"
print("Salidas de simulación, métricas, trayectorias y controles guardadas.")
print(ESTADO_INFORME)
''')
md('''
### 2.11. Verificación personal antes de Fase 3

| Punto | Evidencia a revisar | Estado del estudiante |
|---|---|---|
| Calibración | 182 precios, 181 cambios y último promedio como P0; secciones 2.2–2.4 | Pendiente |
| Convención y consumo | 52 semanas futuras y 50.000 galones para toda la flota; 2.5 | Pendiente |
| Resultados y riesgo | Percentiles, probabilidad de sobrecosto y cobertura de P90; 2.6 y 2.8 | Pendiente |
| Reproducción | Semilla 20261206 y controles; 2.7 | Pendiente |
| Supuestos | Comprender al menos una limitación y su efecto sobre la decisión; 2.9 | Pendiente |

La Fase 2 está ejecutada y sus evidencias quedan para revisión. No se han elegido ni generado los gráficos de Fase 3. Su planificación requerirá el cierre de esta fase y una aprobación independiente.
''')

for c in nb["cells"]:
    s = "".join(c["source"])
    if c["cell_type"] == "markdown":
        s = s.replace("Fase 2 planificada, pendiente de aprobación y sin ejecutar.",
                      "Fase 2 aprobada y ejecutada, pendiente de verificación personal. Fase 3 no iniciada.")
        s = s.replace("La Fase 2 queda planificada, pendiente de aprobación y sin ejecutar.",
                      "La Fase 2 fue aprobada en una intervención posterior; su ejecución se documenta más abajo.")
        s = s.replace("Simulación y presupuesto (Fase 2); dos gráficos y criterios de selección (Fase 3);",
                      "Dos gráficos y criterios de selección (Fase 3);")
    elif c["id"] == "fase1-021":
        s = s.replace("Pendiente del estudiante; Fase 2 no iniciada.",
                      "Tablas y conteos verificados en VS Code; Fase 1 cerrada por el estudiante el 06/12/2026.")
        s = s.replace("Fase 0 cerrada; Fase 1 ejecutada, pendiente de verificación del estudiante; Fase 2 no iniciada",
                      "Fases 0 y 1 cerradas por el estudiante; continuar con la Fase 2 aprobada")
    c["source"] = s.splitlines(keepends=True)
nb["cells"] = [c for c in nb["cells"] if c["id"] != "fase2-planificacion"]
pos = next(i for i,c in enumerate(nb["cells"]) if c["id"] == "fase0-032")
nb["cells"][pos:pos] = nuevas
nb["metadata"]["taller5"].update({"fase": 2, "aprobacion_fase2": "2026-12-06; semilla 20261206; confirmación expresa en registro_chat.md"})
archivo.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Añadidas {len(nuevas)} celdas de Fase 2; total {len(nb['cells'])} celdas.")
