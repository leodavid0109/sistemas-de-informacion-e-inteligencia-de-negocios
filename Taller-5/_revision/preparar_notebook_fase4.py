"""Añade materiales de sustentación sin cambiar o ejecutar los cálculos cerrados."""
from pathlib import Path
import ast
import hashlib
import json
import textwrap

base = Path(__file__).resolve().parents[1]
archivo = base / "Taller_5.ipynb"
nb = json.loads(archivo.read_text(encoding="utf-8"))
if any(c["id"] == "fase4-000" for c in nb["cells"]):
    raise RuntimeError("Los materiales ya existen; actualizar sin duplicarlos.")
codigo_antes = json.dumps([c for c in nb["cells"] if c["cell_type"] == "code"],ensure_ascii=False,sort_keys=True)
protegidos = ["bi.db","U4_sales_forecasting_train.csv","salidas/fase_2/resumen_simulacion.json",
              "salidas/fase_2/costos_anuales.csv","salidas/fase_2/trayectorias_combustible.npz",
              "graficos/01_evolucion_combustible.png","graficos/02_riesgo_presupuesto.png"]
huellas = {f:hashlib.sha256((base/f).read_bytes()).hexdigest() for f in protegidos}
resumen = json.loads((base / "salidas/fase_2/resumen_simulacion.json").read_text(encoding="utf-8"))
por_id = {c["id"]:c for c in nb["cells"]}


def fuente(id_celda):
    return "".join(por_id[id_celda]["source"])


def importe(valor, decimales=2):
    return format(float(valor),f",.{decimales}f").translate(str.maketrans({",":".",".":","}))


def asignacion_textual(id_celda, nombre):
    for nodo in ast.parse(fuente(id_celda)).body:
        if isinstance(nodo,ast.Assign) and any(isinstance(t,ast.Name) and t.id==nombre for t in nodo.targets):
            return ast.literal_eval(nodo.value)
    raise ValueError(nombre)


sql_promedio = asignacion_textual("fase2-004","consulta_combustible")
fuente_funcion = fuente("fase2-011")
nodo_funcion = next(n for n in ast.parse(fuente_funcion).body if isinstance(n,ast.FunctionDef) and n.name=="simular_combustible")
funcion_real = "\n".join(fuente_funcion.splitlines()[nodo_funcion.lineno-1:nodo_funcion.end_lineno])
metricas_reales = "\n".join(l for l in fuente("fase2-013").splitlines()
    if l.startswith(("p5, p50, p90, p95 =","costo_promedio =","prob_sobrecosto_ingenuo =")))
fragmento_hist = "\n".join(l for l in fuente("fase3-009").splitlines()
    if l.startswith(("frecuencias_hist, bordes_hist =","ax_hist.set_ylim(")))
assert "costos = precios.sum(axis=1) * float(consumo)" in funcion_real

pregunta_1 = ("Si el consumo semanal de toda la flota subiera de 50.000 a 55.000 galones, "
              "manteniendo las mismas trayectorias de precios y el criterio P90, "
              "¿qué efecto tendría sobre el presupuesto recomendado?")
nuevas = []


def md(texto):
    nuevas.append({"cell_type":"markdown","id":f"fase4-{len(nuevas):03d}","metadata":{},
                   "source":textwrap.dedent(texto).strip().splitlines(keepends=True)})


md('''
## Fase 4 — Preparación del pitch y defensa del código

**Aprobación expresa del estudiante, 6 de diciembre de 2026:** «Apruebo el plan de la Fase 4. Prepara el resumen del pitch y la guía de defensa del código en el notebook, actualiza el registro y comencemos la práctica con una pregunta a la vez».

Se conserva el [plan aprobado](plan_fase_4.md). Los materiales siguientes preparan la sustentación de 60–90 segundos; se usarán como apoyo de estudio, no como texto para leer ante el profesor. La meta de 80 segundos es orientativa y no una duración de ensayo observada.

Las Fases 0–3 están cerradas por el estudiante. Esta preparación utiliza sus evidencias sin recalcularlas o modificarlas. La práctica del chat, el ensayo personal y la sustentación real se registran por separado. La evaluación del profesor no se presume realizada.
''')
md(f'''
### 4.1. Ficha de respaldo del proyecto

Las cifras proceden del resumen verificado de Fase 2, con semilla 20261206. Los importes de la tabla se presentan con dos decimales; los archivos conservan su precisión completa.

| Dato | Valor para consultar |
|---|---:|
| Presupuesto recomendado | US${importe(resumen['presupuesto_recomendado_USD'])} |
| P90 antes de redondear | US${importe(resumen['P90_USD'])} |
| Cobertura del recomendado | {importe(resumen['cobertura_recomendado']*100,0)} % |
| Sobrecosto del recomendado | {importe(resumen['probabilidad_superar_recomendado']*100,0)} % |
| Presupuesto ingenuo | US${importe(resumen['presupuesto_ingenuo_USD'])} |
| Probabilidad de superar el ingenuo | {importe(resumen['probabilidad_superar_ingenuo']*100)} % |
| Consumo semanal, toda la flota | 50.000 galones |
| Horizonte y escenarios | 52 semanas; 10.000 escenarios |
| Histórico | 182 semanas; 45 tiendas; 181 cambios |
| P0 y fecha de referencia | US${importe(resumen['precio_inicial_USD_galon'],9)}/galón; 26/07/2013 |

P0 es un precio unitario histórico; los presupuestos son gastos anuales. «Cerca de once millones» es una abreviatura oral del recomendado, no un cambio del importe con el que se calculó su cobertura. Los 50.000 galones son de la flota completa, sin multiplicarlos por las 45 tiendas.
''')
md('''
### 4.2. Estructura para hablar con tus palabras

| Tiempo orientativo | Idea central | Qué debes sostener |
|---|---|---|
| 0–25 s | Decisión y riesgo | Abrir con el presupuesto recomendado y su cobertura; contrastarlo con la referencia ingenua. |
| 25–55 s | Elección visual | Línea para evolución e histograma para distribución; explicar el descarte de preguntas macro y territoriales por prioridad del presupuesto. |
| 55–80 s | Límite y cierre | Mencionar un supuesto que podría fallar y recordar que la cobertura depende del modelo. |

Palabras de apoyo: **presupuesto → riesgo → línea → histograma → descartes → supuesto**. No es necesario recitar todos los controles o percentiles. La intervención debe explicar la decisión, no recorrer cada celda del notebook.

Después de estudiarlo, cierra esta sección y ensaya sin leer. Solo se anotará una duración real cuando la comuniques. Todavía no hay ensayo cronometrado registrado.
''')
md(f'''
### 4.3. Resumen del pitch para el informe

La recomendación es presupuestar **US${importe(resumen['presupuesto_recomendado_USD'])}** para el combustible de la flota durante 52 semanas. La cifra se obtiene del P90 de 10.000 escenarios, redondeado hacia arriba al dólar entero, y cubre el 90 % de los costos simulados. El presupuesto ingenuo de US${importe(resumen['presupuesto_ingenuo_USD'])}, basado en mantener constante el último precio, se supera en el {importe(resumen['probabilidad_superar_ingenuo']*100)} % de los escenarios. Con el recomendado, el sobrecosto observado baja al 10 % dentro del modelo.

Se eligió una línea para mostrar la evolución histórica del combustible y un histograma para comunicar la distribución del gasto y la posición de los presupuestos. Se dejaron fuera la relación CPI–desempleo y el ranking de desempleo porque, con dos espacios, se priorizó el costo y el riesgo de la flota. La recomendación está condicionada a que los cambios históricos de 2010–2013 sean representativos; un entorno diferente puede cambiar el riesgo real. El resultado apoya una decisión bajo supuestos explícitos, sin garantizar el gasto futuro.

Este es un resumen escrito del trabajo, no una intervención oral que se afirme ya realizada ni un guion para leer en la sustentación.
''')
md('''
### 4.4. Mapa de defensa del código

Busca el encabezado indicado o el nombre de la función en el notebook. Los números entre corchetes corresponden a la ejecución guardada y pueden cambiar si se altera el orden; las secciones y nombres son las referencias principales.

| Tema | Dónde localizarlo | Qué debes poder explicar |
|---|---|---|
| Promedio semanal y cobertura | 2.2; `consulta_combustible` [30] | Por qué hay un precio promedio por fecha y cómo se comprueban las tiendas. |
| Remuestreo y precios | 2.5; `simular_combustible` [34] | Qué representan índices, factores, filas y columnas. |
| Costo anual | 2.5; `precios.sum(axis=1)` [34] | Por qué se suman 52 semanas por escenario y qué aporta el consumo. |
| Percentiles y sobrecosto | 2.6; `np.percentile` y comparación [35] | Diferencia entre una cifra de costo y una proporción de escenarios. |
| Claves e historia | 1.2–1.3 [18–19] | Distinguir store_id, tienda_sk y fecha_key y cómo se reconstruye el contexto. |
| Integridad del histograma | 3.4; `np.histogram` [43] | Qué cuentan las barras y cómo se evita exagerar sus alturas. |

La defensa debe explicar la operación y su significado de negocio. Nombrar una función sin relacionarla con sus datos no basta.
''')
md(f'''
#### 4.4.1. Consulta real del promedio semanal

```sql
{sql_promedio}
```

**Entrada:** hechos de tiendas con su fecha y su precio de combustible. **Proceso:** las claves recuperan el contexto; `GROUP BY` agrupa por fecha y `AVG` calcula el promedio simple. **Salida:** una fila por semana, con precio y conteos. El orden de fechas importa porque los cambios se calculan entre semanas consecutivas. Los conteos verifican que el promedio esté respaldado por las 45 tiendas, sin asumir ponderaciones de consumo desconocidas.
''')
md(f'''
#### 4.4.2. Función real de simulación

```python
{funcion_real}
```

| Elemento | Entrada y transformación | Salida o significado |
|---|---|---|
| Generador local | Semilla y PCG64 | Fuente de selección aleatoria propia de esta llamada. |
| `indices` | Selecciona posiciones de los 181 cambios con reemplazo | Matriz de 10.000 filas por 52 columnas. |
| `factores` | Convierte cada cambio decimal en `1 + cambio` | Multiplicadores semanales. |
| `cumprod(..., axis=1)` | Acumula multiplicadores a lo largo de cada fila | 52 precios futuros por escenario, partiendo de P0. |
| `sum(axis=1)` | Suma dentro de cada fila | Una suma de precios por escenario, no una suma entre escenarios. |
| `* float(consumo)` | Aplica el volumen semanal común a los precios de esas semanas | Un costo anual en US$ por escenario. |

Cada fila es un año simulado y cada columna una semana futura. La primera columna ya aplica un cambio: P0 no es una semana adicional de gasto. No se suman los cambios porcentuales entre sí; se acumulan sus factores multiplicativamente.

La expresión de costo factoriza un consumo semanal constante: sumar los 52 gastos `precio_semanal × consumo` equivale a multiplicar el consumo por la suma de esos 52 precios. Esa suma no se presenta como un precio unitario mensual. Si se quisiera un consumo diferente por semana, habría que calcular cada gasto con su volumen correspondiente.
''')
md(f'''
#### 4.4.3. Percentiles y proporción de sobrecosto

```python
{metricas_reales}
```

Los percentiles describen posiciones de la distribución de costos; sus valores están en US$. El promedio resume los costos de todos los escenarios. La comparación con el presupuesto produce un verdadero/falso por escenario y su media es la fracción que cumple esa condición. Se utiliza `>` de forma estricta: un costo igual al presupuesto no cuenta como sobrecosto.

El método de percentiles es lineal. La recomendación usa P90 redondeado hacia arriba al dólar entero y comprueba la cobertura del importe recomendado. El histograma es una representación de estos costos; no reemplaza el cálculo con los valores individuales.
''')
md('''
#### 4.4.4. Claves de tienda, calendario e historia

En 1.2, la inserción de tienda envía `store_id`, vigencias y estado actual; **no envía tienda_sk**, que SQLite genera. El hecho guarda esa clave interna y fecha_key. En 1.3, la reconstrucción une hechos con `Dim_Tienda` por tienda_sk y con `Dim_Calendario` por fecha_key.

**Entrada:** una observación tienda-semana y sus medidas. **Salida:** el mismo hecho con código original y fecha legible. La clave de entidad y la clave de versión tienen funciones distintas, aunque sus números puedan coincidir en la carga inicial. Con SCD tipo 2, otra versión conservaría store_id y tendría nueva tienda_sk; los hechos históricos mantienen el contexto que les correspondía.

El archivo solo aporta 45 versiones iniciales. La estructura y los controles están preparados para historia, pero no se inventaron regiones o mudanzas ni se declaró implementado un detector de cambios sin fuente.
''')
md(f'''
#### 4.4.5. Histograma y escala de las barras

```python
{fragmento_hist}
```

`np.histogram` cuenta cuántos costos caen en cada uno de los 40 intervalos. No cuenta tiendas ni semanas. Las alturas representan frecuencias y suman 10.000 escenarios; el eje vertical empieza en cero. El límite superior agrega espacio visual sobre la barra más alta, sin cambiar las frecuencias.

El eje horizontal se muestra en millones de US$ y conserva todos los extremos. Los presupuestos se marcan con sus valores completos divididos por un millón para ubicarlos; los textos abreviados no recalculan la recomendación. La línea del presupuesto ingenuo y el acento del recomendado permiten comparar riesgo sin depender de una leyenda.
''')
md('''
### 4.5. Dinámica de práctica

Se plantea una sola pregunta activa. Primero responde con tus palabras, sin ejecutar o modificar la entrega para anticipar el resultado. Después se registrará tu respuesta y se dará retroalimentación; si hace falta comprobar una predicción, la prueba se hará de forma aislada.

Las siguientes preguntas se formularán únicamente después de tratar la actual. No se anticipan respuestas del estudiante ni se registran aciertos, ensayos o tiempos inexistentes. La práctica no completa las cinco preguntas de comprobación individual que la guía reserva al estudiante.
''')
md(f'''
### 4.6. Práctica — pregunta 1 activa

Fragmento real, sección 2.5:

```python
costos = precios.sum(axis=1) * float(consumo)
```

**Pregunta 1:** {pregunta_1}

| Registro | Estado |
|---|---|
| Respuesta del estudiante | Pendiente |
| Retroalimentación | Pendiente de recibir la respuesta |
| Comprobación aislada | No ejecutada; primero se espera la predicción |
| Siguiente pregunta | Todavía no planteada |

No se calculará o mostrará aquí la respuesta de este cambio antes de tu intento. Las cifras oficiales continúan usando 50.000 galones por semana.
''')
md('''
### 4.7. Ensayo personal y presentación real

Para el ensayo, habla sin leer durante 60–90 segundos y comunica después tu duración real. Usa el esquema de 4.2 como guía de estudio, no como cronómetro observado. Comprueba que abres con la recomendación, explicas su riesgo, justificas gráficos y descartes y cierras con un supuesto pertinente.

| Actividad | Estado documentado |
|---|---|
| Materiales de apoyo | Preparados: ficha, estructura, resumen y guía de código |
| Práctica de preguntas | Iniciada: pregunta 1, respuesta pendiente |
| Ensayo cronometrado | No realizado o reportado en este chat |
| Duración observada o reportada | Sin dato |
| Sustentación real ante el profesor | Pendiente de confirmación; no se presume realizada |
| Evaluación del profesor | No reportada |

El cierre de la preparación no equivale a haber presentado en clase. La Fase 4 permanece en práctica y pendiente de revisión y cierre; la metacognición de Fase 5 no está iniciada.
''')

for c in nb["cells"]:
    if c["cell_type"] != "markdown":
        continue
    s = "".join(c["source"])
    if c["id"]=="fase0-000":
        s="\n".join("**Avance de este informe:** Fases 0–3 cerradas. Fase 4 aprobada: materiales preparados y práctica iniciada, con respuesta a la pregunta 1 pendiente." if l.startswith("**Avance de este informe:**") else l for l in s.split("\n"))
        s=s.replace("la Fase 4 está planificada y pendiente de aprobación.","la Fase 4 tiene materiales preparados y está en práctica guiada.")
    s=s.replace("La Fase 4 tiene un plan pendiente de aprobación; no se han preparado todavía sus materiales ni realizado ensayos o sustentación.",
                "La Fase 4 fue aprobada posteriormente; sus materiales y estado de práctica se documentan más abajo. La sustentación real no se presume realizada.")
    c["source"]=s.splitlines(keepends=True)

nb["cells"]=[c for c in nb["cells"] if c["id"]!="fase4-planificacion"]
pos=next(i for i,c in enumerate(nb["cells"]) if c["id"]=="fase0-032")
nb["cells"][pos:pos]=nuevas
nb["metadata"]["taller5"].update({
    "fase":4,"estado":"Fases 0–3 cerradas; materiales de Fase 4 preparados; pregunta 1 pendiente; sustentación real sin confirmar",
    "aprobacion_fase4":"2026-12-06; preparación de resumen y guía, práctica de una pregunta a la vez",
    "practica_fase4":{"pregunta_actual":1,"pregunta":pregunta_1,"respuesta_estudiante":None,
                       "retroalimentacion":None,"comprobacion_ejecutada":False,"ensayo_cronometrado":None},
    "sustentacion_real":"Pendiente de confirmación del estudiante.",
})
assert codigo_antes==json.dumps([c for c in nb["cells"] if c["cell_type"]=="code"],ensure_ascii=False,sort_keys=True)
archivo.write_text(json.dumps(nb,ensure_ascii=False,indent=1),encoding="utf-8")
assert all(hashlib.sha256((base/f).read_bytes()).hexdigest()==h for f,h in huellas.items())
reporte={"materiales_fase4_preparados":True,"codigo_y_salidas_previas_conservados":True,
    "datos_y_graficos_sin_cambios":True,"fragmentos_extraidos_del_codigo_real":True,
    "nuevas_celdas_markdown":len(nuevas),"celdas_totales":len(nb["cells"]),
    "celdas_codigo":sum(c["cell_type"]=="code" for c in nb["cells"]),
    "pregunta_actual":1,"respuesta_recibida":False,"prueba_del_cambio_ejecutada":False,
    "sustentacion_real_reportada":False,"huellas_preservadas":huellas}
(base/"_revision/resultado_preparacion_fase_4.json").write_text(json.dumps(reporte,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in reporte.items() if k!="huellas_preservadas"},ensure_ascii=False,indent=2))
