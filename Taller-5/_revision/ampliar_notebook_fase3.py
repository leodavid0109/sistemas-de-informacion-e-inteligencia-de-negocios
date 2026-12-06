"""Añade los dos gráficos aprobados y sus controles al informe acumulado."""
from pathlib import Path
import json
import textwrap

base = Path(__file__).resolve().parents[1]
archivo = base / "Taller_5.ipynb"
nb = json.loads(archivo.read_text(encoding="utf-8"))
if any(c["id"] == "fase3-000" for c in nb["cells"]):
    raise RuntimeError("La fase ya está añadida. Editar sin duplicarla.")
nuevas = []


def celda(tipo, texto):
    c = {"cell_type": tipo, "id": f"fase3-{len(nuevas):03d}", "metadata": {},
         "source": textwrap.dedent(texto).strip().splitlines(keepends=True)}
    if tipo == "code":
        c.update(execution_count=None, outputs=[])
    nuevas.append(c)


def md(texto):
    celda("markdown", texto)


def code(texto):
    celda("code", texto)


md('''
## Fase 3 — Dos gráficos para decidir el presupuesto

**Aprobación del estudiante, 6 de diciembre de 2026:** «Apruebo el plan de la Fase 3. Prepara Matplotlib, genera los dos gráficos, amplía el notebook y actualiza el registro. Muéstrame los resultados para verificarlos antes de pasar a la Fase 4».

Se conserva el [plan aprobado](plan_fase_3.md). Las Fases 0, 1 y 2 están cerradas por el estudiante. El propósito es mostrar el contexto del costo unitario y la distribución del riesgo, manteniendo las cifras verificadas y limitando la vista a dos gráficos legibles en iPad.

Se aplica explícitamente la Regla de Oro de la actividad: **principios de Edward Tufte, sin cuadrículas ni bordes superior y derecho, un color corporativo y un acento para lo destacado, etiquetas directas en lugar de leyendas, barras desde cero y tipografía legible en iPad**. No se cambia el modelo para mejorar la apariencia de los gráficos.
''')
md('''
### 3.1. Selección y descarte de preguntas

| Pregunta | Decisión y tipo | Argumento de negocio |
|---|---|---|
| Evolución del precio del combustible | Elegida: líneas | Conecta el precio histórico con P0 y muestra el contexto de variación que alimenta el modelo. |
| Distribución del costo anual y posición del ingenuo | Elegida: histograma | Responde directamente cuánto riesgo tiene el presupuesto y dónde queda la recomendación. |
| Relación CPI–desempleo | Descartada de esta vista | Explora el entorno económico, pero no determina directamente el presupuesto de combustible; además, falta el tramo final de ambas variables. |
| Cinco tiendas con mayor desempleo | Descartada de esta vista | Apoya priorización territorial o comercial; con dos espacios se priorizan costo y riesgo de la flota. |

La restricción obliga a priorizar, no a declarar inútiles las preguntas descartadas. El gráfico histórico no demuestra que los patrones continúen ni comprueba por sí solo la independencia del remuestreo.
''')
md('''
### 3.2. Preparar la herramienta y preservar las fuentes

Matplotlib genera los gráficos desde datos numéricos y los guarda como PNG. El notebook utiliza la instalación del entorno si está disponible; en el entorno de preparación usa las dependencias locales del proyecto, sin reemplazar numpy o pandas. En otro computador o Colab se pueden instalar las bibliotecas indicadas en `requirements.txt`.

Se utiliza el backend no interactivo Agg para exportar sin ventanas. La clase de salida de abajo devuelve el PNG mediante el protocolo estándar de representación de Jupyter: las imágenes quedan embebidas en las salidas guardadas, además de sus archivos en `graficos/`.
''')
code(r'''
import importlib.util
import sys

if importlib.util.find_spec("matplotlib") is None:
    dependencias_locales = carpeta_datos / "_revision" / "dependencias"
    if dependencias_locales.is_dir():
        sys.path.insert(0, str(dependencias_locales))
if importlib.util.find_spec("matplotlib") is None:
    raise RuntimeError("Instala las dependencias de requirements.txt en el kernel seleccionado.")
os.environ.setdefault("MPLCONFIGDIR", str(carpeta_datos / "_revision" / "cache_matplotlib"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter, MaxNLocator

class ImagenGrafico:
    def __init__(self, ruta):
        self.ruta = Path(ruta)
    def _repr_png_(self):
        return self.ruta.read_bytes(), {"width": 1024}
    def __repr__(self):
        return f"Gráfico guardado: {self.ruta.name}"

BASE_AZUL = "#1F4E79"
ACENTO = "#D97706"
TEXTO = "#1F2937"
NEUTRO = "#64748B"
DPI_GRAFICOS = 160
TAMANO_GRAFICOS = (12.8, 4.8)  # 2048 × 768; vista al 50 %: 1024 × 384.
N_INTERVALOS = 40
carpeta_graficos = carpeta_datos / "graficos"
salidas_fase3 = carpeta_datos / "salidas" / "fase_3"
carpeta_graficos.mkdir(parents=True, exist_ok=True)
salidas_fase3.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 14,
    "axes.labelsize": 14, "xtick.labelsize": 14, "ytick.labelsize": 14,
    "figure.facecolor": "white", "axes.facecolor": "white", "axes.grid": False,
    "text.color": TEXTO, "axes.labelcolor": TEXTO, "xtick.color": TEXTO, "ytick.color": TEXTO,
    "savefig.facecolor": "white", "axes.unicode_minus": True})
controles_graficos = []

def controlar_grafico(nombre, observado, esperado):
    cumple = bool(observado == esperado)
    controles_graficos.append({"Control": nombre, "Observado": observado, "Esperado": esperado, "Cumple": cumple})
    if not cumple:
        raise AssertionError(f"{nombre}: {observado}; esperado {esperado}.")

def limpiar_ejes(ax):
    ax.grid(False, which="both", axis="both")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for nombre in ["left", "bottom"]:
        ax.spines[nombre].set_color(NEUTRO)
        ax.spines[nombre].set_linewidth(0.7)
    ax.tick_params(length=3, width=0.7, pad=7)

archivos_fuente_graficos = [archivo_csv, ruta_bd,
    salidas_fase2 / "serie_combustible_semanal.csv", salidas_fase2 / "costos_anuales.csv",
    salidas_fase2 / "resumen_simulacion.json", salidas_fase2 / "trayectorias_combustible.npz"]
huellas_antes_graficos = {str(p.relative_to(carpeta_datos)): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in archivos_fuente_graficos}
print(f"Matplotlib {matplotlib.__version__}; numpy {np.__version__}; pandas {pd.__version__}")
print("Estilo definido: azul y acento ámbar, etiquetas directas y fondo blanco.")
''')
code(r'''
serie_grafico = pd.read_csv(salidas_fase2 / "serie_combustible_semanal.csv", float_precision="round_trip")
serie_grafico["Fecha"] = pd.to_datetime(serie_grafico["Fecha"], format="%Y-%m-%d")
costos_grafico = pd.read_csv(salidas_fase2 / "costos_anuales.csv", float_precision="round_trip")
resumen_grafico = json.loads((salidas_fase2 / "resumen_simulacion.json").read_text(encoding="utf-8"))
fechas_grafico = serie_grafico["Fecha"].to_numpy()
precios_grafico = serie_grafico["Precio_promedio_USD_galon"].to_numpy(dtype=float)
costos_para_hist = costos_grafico["Costo_anual_USD"].to_numpy(dtype=float)
ingenuo_grafico = float(resumen_grafico["presupuesto_ingenuo_USD"])
recomendado_grafico = float(resumen_grafico["presupuesto_recomendado_USD"])
riesgo_ingenuo_grafico = float(np.mean(costos_para_hist > ingenuo_grafico))
cobertura_grafico = float(np.mean(costos_para_hist <= recomendado_grafico))
controlar_grafico("Puntos históricos", len(serie_grafico), 182)
controlar_grafico("Tiendas por semana", bool(serie_grafico["Tiendas"].eq(45).all()), True)
controlar_grafico("Fechas ordenadas sin duplicación", bool(serie_grafico["Fecha"].is_monotonic_increasing and serie_grafico["Fecha"].is_unique), True)
controlar_grafico("Precios iguales a Fase 2", bool(np.array_equal(precios_grafico, precios_historicos)), True)
controlar_grafico("Escenarios completos", len(costos_para_hist), 10000)
controlar_grafico("Costos iguales a Fase 2", bool(np.array_equal(costos_para_hist, costos_anuales)), True)
controlar_grafico("Presupuesto ingenuo conservado", ingenuo_grafico, presupuesto_ingenuo)
controlar_grafico("Recomendación conservada", recomendado_grafico, presupuesto_recomendado)
controlar_grafico("Riesgo ingenuo conservado", riesgo_ingenuo_grafico, prob_sobrecosto_ingenuo)
controlar_grafico("Cobertura conservada", cobertura_grafico, cobertura_recomendado)
print("Fuentes y referencias coinciden con los resultados cerrados de Fase 2.")
''')
md('''
### 3.3. Gráfico 1: evolución del combustible

La pregunta es temporal, por eso se representa mediante una línea que conecta los 182 promedios semanales ordenados, sin suavizar. El último punto se destaca porque es P0, el precio inicial de las trayectorias. El eje vertical comienza en cero para contextualizar la magnitud sin amplificar la variación.
''')
code(r'''
fig_linea, ax_linea = plt.subplots(figsize=TAMANO_GRAFICOS, dpi=DPI_GRAFICOS)
fig_linea.subplots_adjust(left=0.085, right=0.80, bottom=0.24, top=0.76)
fig_linea.text(0.085, 0.93, "Evolución del precio del combustible", fontsize=18, weight="bold")
fig_linea.text(0.085, 0.85, "45 tiendas · promedio semanal · febrero de 2010–julio de 2013", fontsize=13.5, color=NEUTRO)
linea_precio, = ax_linea.plot(serie_grafico["Fecha"], precios_grafico, color=BASE_AZUL, linewidth=2.0)
ax_linea.scatter([serie_grafico["Fecha"].iloc[-1]], [precios_grafico[-1]], s=36, color=ACENTO, zorder=4)
ax_linea.annotate(f"P0 · US$ {numero_es(precios_grafico[-1], 3)}\n26 jul 2013",
    xy=(serie_grafico["Fecha"].iloc[-1], precios_grafico[-1]), xytext=(10,0),
    textcoords="offset points", ha="left", va="center", fontsize=14, color=ACENTO, weight="bold", annotation_clip=False)
ax_linea.set_ylim(0, float(np.ceil(precios_grafico.max()*2)/2))
ax_linea.set_xlim(serie_grafico["Fecha"].iloc[0] - pd.Timedelta(days=14), serie_grafico["Fecha"].iloc[-1] + pd.Timedelta(days=14))
ax_linea.set_xticks([pd.Timestamp("2010-02-05"), pd.Timestamp("2011-01-01"), pd.Timestamp("2012-01-01"), pd.Timestamp("2013-01-01")],
                    ["feb 2010", "2011", "2012", "2013"])
ax_linea.set_yticks(np.arange(0, ax_linea.get_ylim()[1]+0.001, 1))
ax_linea.yaxis.set_major_formatter(FuncFormatter(lambda x,pos: numero_es(x,0)))
ax_linea.set_ylabel("US$/galón", labelpad=10)
limpiar_ejes(ax_linea)
fig_linea.text(0.085, 0.075, "Fuente: serie semanal verificada de Fase 2, derivada de bi.db · 182 observaciones", fontsize=12.5, color=NEUTRO)
fig_linea.text(0.085, 0.025, "Precios históricos del ejercicio; no son cotizaciones actuales ni un pronóstico por sí solos.", fontsize=12.5, color=NEUTRO)
ruta_linea = carpeta_graficos / "01_evolucion_combustible.png"
fig_linea.canvas.draw()
fig_linea.savefig(ruta_linea, dpi=DPI_GRAFICOS)
controlar_grafico("Línea conserva 182 puntos", len(linea_precio.get_ydata()), 182)
controlar_grafico("Valores trazados coinciden con fuente", bool(np.array_equal(linea_precio.get_ydata(), precios_grafico)), True)
controlar_grafico("Fechas trazadas coinciden con fuente", bool(np.array_equal(linea_precio.get_xdata(orig=False), mdates.date2num(fechas_grafico))), True)
controlar_grafico("Línea desde cero", float(ax_linea.get_ylim()[0]), 0.0)
controlar_grafico("Línea sin leyenda", ax_linea.get_legend() is None, True)
plt.close(fig_linea)
ImagenGrafico(ruta_linea)
''')
md('''
**Lectura de negocio:** el histórico sitúa el costo unitario y el precio de partida en su contexto temporal. El P0 destacado es el promedio de la última semana disponible, no un precio actual ni la predicción de las semanas futuras. La variación visible motiva tratar el precio como incierto; no demuestra que la historia deba repetirse.
''')
md('''
### 3.4. Gráfico 2: distribución del costo anual

La pregunta es de distribución y riesgo, por eso se usa un histograma de los 10.000 costos. Sus 40 intervalos iguales cubren todo el rango observado, con alturas proporcionales al número de escenarios. El eje vertical comienza en cero. El eje horizontal expresa millones de US$; no se requiere origen cero para la posición de los intervalos.

La referencia del ingenuo es discontinua y la recomendación es de acento. El presupuesto recomendado y el P90 están separados por menos de un dólar: se muestra una sola referencia, etiquetada como P90 redondeado. Las probabilidades proceden de los costos individuales y no de una estimación visual de áreas de barras.
''')
code(r'''
frecuencias_hist, bordes_hist = np.histogram(costos_para_hist, bins=N_INTERVALOS)
tabla_histograma = pd.DataFrame({"Intervalo": np.arange(1,N_INTERVALOS+1),
    "Desde_USD": bordes_hist[:-1], "Hasta_USD": bordes_hist[1:], "Escenarios": frecuencias_hist})
tabla_histograma["Ultimo_intervalo_incluye_maximo"] = tabla_histograma["Intervalo"].eq(N_INTERVALOS)
fig_hist, ax_hist = plt.subplots(figsize=TAMANO_GRAFICOS, dpi=DPI_GRAFICOS)
fig_hist.subplots_adjust(left=0.085, right=0.975, bottom=0.26, top=0.69)
fig_hist.text(0.085, 0.93,
    f"Con US$ {numero_es(recomendado_grafico/1e6,2)} M, la cobertura simulada es {numero_es(cobertura_grafico*100,0)} %",
    fontsize=18, weight="bold")
fig_hist.text(0.085, 0.85, "10.000 escenarios · 52 semanas · 50.000 galones/semana, total de la flota", fontsize=13.5, color=NEUTRO)
barras_hist = ax_hist.bar(bordes_hist[:-1]/1e6, frecuencias_hist,
    width=np.diff(bordes_hist)/1e6, align="edge", color=BASE_AZUL, edgecolor="none", linewidth=0)
marca_ingenuo = ax_hist.axvline(ingenuo_grafico/1e6, color=TEXTO, gapcolor="white", linestyle=(0,(4,3)), linewidth=1.6)
marca_recomendado = ax_hist.axvline(recomendado_grafico/1e6, color=ACENTO, linewidth=2.0)
ax_hist.text(ingenuo_grafico/1e6-0.025, 1.045,
    f"Ingenuo · US$ {numero_es(ingenuo_grafico/1e6,2)} M", transform=ax_hist.get_xaxis_transform(),
    ha="right", va="bottom", color=TEXTO, fontsize=14, weight="bold")
ax_hist.text(recomendado_grafico/1e6+0.025, 1.045,
    f"P90 redondeado · US$ {numero_es(recomendado_grafico/1e6,2)} M", transform=ax_hist.get_xaxis_transform(),
    ha="left", va="bottom", color=ACENTO, fontsize=14, weight="bold")
ax_hist.set_ylim(0, float(frecuencias_hist.max()*1.13))
amplitud = bordes_hist[-1]-bordes_hist[0]
ax_hist.set_xlim((bordes_hist[0]-amplitud*0.015)/1e6, (bordes_hist[-1]+amplitud*0.015)/1e6)
ax_hist.set_ylabel("Escenarios", labelpad=10)
ax_hist.set_xlabel("Costo anual (millones de US$)", labelpad=9)
ax_hist.xaxis.set_major_locator(MaxNLocator(nbins=6))
ax_hist.xaxis.set_major_formatter(FuncFormatter(lambda x,pos: numero_es(x,1)))
ax_hist.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
ax_hist.yaxis.set_major_formatter(FuncFormatter(lambda x,pos: numero_es(x,0)))
limpiar_ejes(ax_hist)
fig_hist.text(0.085, 0.075,
    f"Sobrecosto: ingenuo {numero_es(riesgo_ingenuo_grafico*100,2)} % · recomendado {numero_es((1-cobertura_grafico)*100,2)} %",
    fontsize=14, color=TEXTO)
fig_hist.text(0.085, 0.025,
    "Fuente: simulación Fase 2 · semilla 20261206 · Cobertura condicionada a los supuestos del modelo.",
    fontsize=12.5, color=NEUTRO)
ruta_histograma = carpeta_graficos / "02_riesgo_presupuesto.png"
fig_hist.canvas.draw()
fig_hist.savefig(ruta_histograma, dpi=DPI_GRAFICOS)
controlar_grafico("Intervalos del histograma", len(frecuencias_hist), 40)
controlar_grafico("Escenarios representados en histograma", int(frecuencias_hist.sum()), 10000)
controlar_grafico("Intervalos de igual ancho", bool(np.allclose(np.diff(bordes_hist), np.diff(bordes_hist)[0], rtol=0, atol=1e-8)), True)
controlar_grafico("Rango completo de costos", bool(bordes_hist[0]<=costos_para_hist.min() and bordes_hist[-1]>=costos_para_hist.max()), True)
controlar_grafico("Alturas corresponden a frecuencias", bool(np.array_equal([b.get_height() for b in barras_hist], frecuencias_hist)), True)
controlar_grafico("Frecuencias desde cero", float(ax_hist.get_ylim()[0]), 0.0)
controlar_grafico("Referencia ingenua correcta", bool(np.allclose(marca_ingenuo.get_xdata(), ingenuo_grafico/1e6, rtol=0, atol=1e-12)), True)
controlar_grafico("Referencia recomendada correcta", bool(np.allclose(marca_recomendado.get_xdata(), recomendado_grafico/1e6, rtol=0, atol=1e-12)), True)
controlar_grafico("Histograma sin leyenda", ax_hist.get_legend() is None, True)
plt.close(fig_hist)
ImagenGrafico(ruta_histograma)
''')
md('''
**Lectura de negocio:** el presupuesto ingenuo se sitúa por debajo de numerosos costos simulados y presenta 79,41 % de sobrecosto. El presupuesto recomendado de US$10.999.100 cubre 90 % de los escenarios y deja 10 % por encima. La etiqueta abreviada de US$11,00 millones es solo presentación; la referencia vertical y el cálculo de cobertura usan el importe completo. Esta cobertura está condicionada al histórico, independencia de cambios, consumo fijo y promedio simple de tiendas.
''')
md('''
### 3.5. Integridad gráfica y controles

Para comprobar el factor de mentira del histograma, se comparan dos barras positivas de distinta frecuencia. Se mide su altura en coordenadas de pantalla desde cero y se divide su variación relativa por la variación relativa de las frecuencias. Un resultado cercano a 1 comprueba la proporcionalidad geométrica de esas barras en el eje lineal; no sustituye la inspección visual ni mide todas las posibles interpretaciones del gráfico.

Se revisan también ausencia de cuadrícula, leyenda y bordes superior/derecho, colores y etiquetas principales de al menos 14 puntos. Las notas de fuente usan 12,5 puntos; al revisar a 1024 píxeles se comprobará su lectura junto con el resto del diseño.
''')
code(r'''
positivos = np.flatnonzero(frecuencias_hist > 0)
i_menor = positivos[np.argmin(frecuencias_hist[positivos])]
i_mayor = positivos[np.argmax(frecuencias_hist[positivos])]

def altura_en_pixeles(ax, barra):
    x = barra.get_x() + barra.get_width()/2
    return float(ax.transData.transform((x,barra.get_height()))[1] - ax.transData.transform((x,0))[1])

h_menor = altura_en_pixeles(ax_hist,barras_hist[i_menor])
h_mayor = altura_en_pixeles(ax_hist,barras_hist[i_mayor])
variacion_datos = (float(frecuencias_hist[i_mayor])-float(frecuencias_hist[i_menor]))/float(frecuencias_hist[i_menor])
variacion_grafica = (h_mayor-h_menor)/h_menor
factor_mentira_histograma = variacion_grafica/variacion_datos
controlar_grafico("Factor geométrico del histograma cercano a 1", bool(abs(factor_mentira_histograma-1)<=1e-9), True)
for nombre,ax in [("Línea",ax_linea),("Histograma",ax_hist)]:
    controlar_grafico(f"{nombre}: bordes superior/derecho ocultos", not ax.spines["top"].get_visible() and not ax.spines["right"].get_visible(), True)
    controlar_grafico(f"{nombre}: sin cuadrícula", not any(l.get_visible() for l in list(ax.get_xgridlines())+list(ax.get_ygridlines())), True)
    controlar_grafico(f"{nombre}: ejes lineales", ax.get_xscale()=="linear" and ax.get_yscale()=="linear", True)
    controlar_grafico(f"{nombre}: etiquetas principales >=14 puntos", all(t.get_fontsize()>=14 for t in ax.get_xticklabels()+ax.get_yticklabels()), True)
controlar_grafico("Color de línea corporativo", linea_precio.get_color(), BASE_AZUL)
controlar_grafico("Color de referencia de acento", marca_recomendado.get_color(), ACENTO)
for p in archivos_fuente_graficos:
    nombre = str(p.relative_to(carpeta_datos))
    controlar_grafico(f"Fuente conservada: {p.name}", hashlib.sha256(p.read_bytes()).hexdigest()==huellas_antes_graficos[nombre], True)
tabla_controles_fase3 = pd.DataFrame(controles_graficos)
print(f"Factor geométrico comprobado del histograma: {factor_mentira_histograma:.12f}")
tabla_controles_fase3
''')
md('''
### 3.6. Guardar las evidencias de diseño

Los PNG se guardan en `graficos/` y están embebidos en las salidas de este notebook. El CSV de intervalos permite revisar que el histograma representa todos los escenarios; el último intervalo incluye el máximo. El resumen registra colores, tamaños, intervalos, referencias, versiones y controles. La inspección visual de las exportaciones y la repetición independiente se documentan después de abrir las imágenes, en la bitácora; no se presentan como una revisión personal del estudiante.
''')
code(r'''
tabla_histograma.to_csv(salidas_fase3 / "frecuencias_histograma.csv", index=False, encoding="utf-8-sig")
tabla_controles_fase3.to_csv(salidas_fase3 / "controles_graficos.csv", index=False, encoding="utf-8-sig")
resumen_fase3 = {
    "fase":3,"graficos":[str(ruta_linea.relative_to(carpeta_datos)),str(ruta_histograma.relative_to(carpeta_datos))],
    "elegidos":["Evolución del combustible: líneas","Distribución de costo anual: histograma"],
    "descartados":["Relación CPI-desempleo","Cinco tiendas con mayor desempleo"],
    "matplotlib":matplotlib.__version__,"numpy":np.__version__,"pandas":pd.__version__,"backend":matplotlib.get_backend(),
    "color_base":BASE_AZUL,"color_acento":ACENTO,"tamano_pulgadas":list(TAMANO_GRAFICOS),"dpi":DPI_GRAFICOS,
    "pixeles_por_imagen":[2048,768],"ancho_presentacion_notebook":1024,"intervalos_histograma":N_INTERVALOS,
    "puntos_linea":len(precios_grafico),"escenarios_histograma":int(frecuencias_hist.sum()),
    "presupuesto_ingenuo_USD":ingenuo_grafico,"presupuesto_recomendado_USD":recomendado_grafico,
    "riesgo_ingenuo":riesgo_ingenuo_grafico,"cobertura_recomendado":cobertura_grafico,
    "factor_mentira_geometrico_histograma":float(factor_mentira_histograma),
    "controles_cumplidos":int(tabla_controles_fase3["Cumple"].sum()),"controles_totales":len(tabla_controles_fase3),
    "huellas_fuente":huellas_antes_graficos,
    "verificacion_personal_fase3":"Pendiente del estudiante; Fase 4 no iniciada.",
}
(salidas_fase3 / "resumen_graficos.json").write_text(json.dumps(resumen_fase3,ensure_ascii=False,indent=2),encoding="utf-8")
ESTADO_INFORME = "Fases 0, 1 y 2 cerradas; Fase 3 ejecutada, pendiente de revisión del estudiante; Fase 4 no iniciada"
print("Dos gráficos y evidencias guardados. Las cifras y los parámetros de Fase 2 se conservan.")
print(ESTADO_INFORME)
''')
md('''
### 3.7. Verificación personal antes de Fase 4

| Punto | Evidencia | Estado del estudiante |
|---|---|---|
| Elección y descarte | Sección 3.1: dos preguntas elegidas y dos descartadas con argumento | Pendiente |
| Evolución | Gráfico 1, 182 semanas y P0 histórico claramente identificado | Pendiente |
| Riesgo de presupuesto | Gráfico 2, 10.000 costos y dos referencias de presupuesto | Pendiente |
| Minimalismo e integridad | Etiquetas, unidades, color, ejes y controles de 3.5 | Pendiente |
| Lectura en iPad | Revisar las imágenes a un ancho cercano a 1024 píxeles | Pendiente |

La Fase 3 está ejecutada y se presenta para revisión. La sustentación de Fase 4 y la metacognición de Fase 5 conservan su planificación y aprobación independientes.
''')

for c in nb["cells"]:
    s = "".join(c["source"])
    if c["cell_type"] == "markdown":
        s = s.replace("Fase 3 planificada, pendiente de aprobación y sin ejecutar.",
                      "Fase 3 aprobada y ejecutada, pendiente de verificación personal. Fase 4 no iniciada.")
        s = s.replace("la Fase 3 está planificada y pendiente de aprobación.",
                      "la Fase 3 está aprobada y sus resultados se documentan más abajo.")
        s = s.replace("La Fase 3 está planificada con dos gráficos propuestos, pendiente de aprobación y sin generar imágenes.",
                      "La Fase 3 fue aprobada posteriormente y sus imágenes se documentan más abajo.")
        s = s.replace("Dos gráficos y criterios de selección (Fase 3); resumen del pitch (Fase 4);",
                      "Resumen del pitch (Fase 4);")
    elif c["id"] == "fase2-021":
        s = s.replace("Pendiente del estudiante; Fase 3 no iniciada.",
                      "Resultados y controles confirmados por el estudiante; Fase 2 cerrada el 06/12/2026.")
        s = s.replace("Fases 0 y 1 cerradas; Fase 2 ejecutada, pendiente de verificación del estudiante; Fase 3 no iniciada",
                      "Fases 0, 1 y 2 cerradas por el estudiante; continuar con Fase 3 aprobada")
    c["source"] = s.splitlines(keepends=True)
nb["cells"] = [c for c in nb["cells"] if c["id"] != "fase3-planificacion"]
pos = next(i for i,c in enumerate(nb["cells"]) if c["id"] == "fase0-032")
nb["cells"][pos:pos] = nuevas
nb["metadata"]["taller5"].update({"fase":3,"aprobacion_fase3":"2026-12-06; confirmación expresa en registro_chat.md"})
archivo.write_text(json.dumps(nb,ensure_ascii=False,indent=1),encoding="utf-8")
print(f"Añadidas {len(nuevas)} celdas de Fase 3; total {len(nb['cells'])}.")
