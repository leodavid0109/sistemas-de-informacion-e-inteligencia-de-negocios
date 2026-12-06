"""Añade explicación de negocio y registra la revisión comunicada por el estudiante.

No modifica ni ejecuta celdas de cálculo y conserva sus salidas anteriores.
"""
from pathlib import Path
import hashlib
import json
import textwrap

base = Path(__file__).resolve().parents[1]
archivo = base / "Taller_5.ipynb"
nb = json.loads(archivo.read_text(encoding="utf-8"))
codigos_antes = json.dumps([c for c in nb["cells"] if c["cell_type"] == "code"], ensure_ascii=False, sort_keys=True)

explicacion = r'''
### 0.7.1. Qué significan los nulos para el negocio

**Revisión del estudiante, 6 de diciembre de 2026:** comunicó que verificó las fechas, los conteos y los faltantes. Solicitó profundizar en el significado de negocio y las alternativas antes de avanzar. No comunicó todavía una aprobación final de la política de nulos ni de la Fase 1.

#### CPI: nivel de precios del entorno

`CPI` es el índice de precios al consumidor: resume el nivel de precios de una canasta de bienes y servicios. Para una tienda aporta contexto sobre el costo de vida y permite estudiar cambios de precios a lo largo del tiempo. Si los ingresos de los compradores no acompañaran un aumento del costo de vida, podría disminuir su capacidad de compra; esto es una interpretación económica posible, no una relación causal demostrada por este archivo.

Un CPI de **217,9980849** no significa una inflación de 217,998 % ni un gasto de US$217,998. Es un nivel de índice. La inflación se calcula a partir de la variación del índice entre periodos comparables. La base de referencia no está documentada en el material suministrado, por lo que no debemos interpretar diferencias de nivel entre zonas sin verificar su comparabilidad.

Un nulo significa que **no conocemos el índice para esa tienda-semana**. No indica precios cero ni estabilidad del costo de vida.

#### Unemployment: desempleo del entorno

`Unemployment` es la tasa de desempleo asociada al entorno de la tienda. Ayuda a describir el riesgo económico de la zona y posibles presiones sobre la demanda. Un desempleo mayor podría relacionarse con menor capacidad de compra y mayor sensibilidad al precio, pero el archivo no demuestra ese efecto sobre ventas.

Un valor de **7,866** se interpreta como aproximadamente **7,87 %** de la fuerza laboral desempleada. No es el porcentaje de empleados despedidos por Walmart ni el porcentaje de toda la población que carece de trabajo.

Un nulo significa **tasa no disponible para esa observación**. Rellenarlo con cero afirmaría, sin evidencia, que no hubo desempleo.

#### MarkDown1 a MarkDown5: información de promociones

Son cinco variables anonimizadas relacionadas con rebajas promocionales de Walmart. Pueden servir para describir actividad promocional; en general, una rebaja puede estimular la demanda y modificar el margen, pero evaluar esos efectos exige información de ventas y costos que este CSV no contiene.

La [descripción de los datos de la competencia original de Walmart en Kaggle](https://www.kaggle.com/c/walmart-recruiting-store-sales-forecasting/data) indica que los MarkDown están anonimizados y que su disponibilidad comienza en noviembre de 2011, con ausencias en algunas tiendas y fechas. No identifica qué producto, canal o clase de campaña representa cada número de columna. Tampoco debemos asumir aquí que sus valores son porcentajes de descuento o asignarles una unidad monetaria no documentada.

Los cinco campos comparten esa definición general: no hay información suficiente para afirmar que MarkDown1 sea, por ejemplo, una promoción de alimentos y MarkDown2 una promoción de ropa. Un nulo indica **información promocional no disponible**, no una promoción de valor cero.

#### Ejemplos reales del CSV

Estos valores son una lectura del archivo original de la actividad; los decimales se muestran con coma. El guion «sin dato» representa `NA`, no un cero. Las tablas son ejemplos documentales de este archivo, no resultados de una imputación.

**Indicadores económicos, tienda 1:**

| Fecha | CPI | Unemployment |
|---|---:|---:|
| 05/02/2010 | 211,0963582 | 8,106 % |
| 11/11/2011 | 217,9980849 | 7,866 % |
| 26/04/2013 | 225,1701596 | 6,314 % |
| 03/05/2013 | Sin dato | Sin dato |

El salto de abril a mayo no demuestra que los indicadores bajaran o se mantuvieran: a partir de esa fecha dejan de estar disponibles en este archivo. CPI y desempleo tienen 585 faltantes cada uno: 13 semanas por las 45 tiendas.

**Promociones, tienda 1:**

| Fecha | MarkDown1 | MarkDown2 | MarkDown3 | MarkDown4 | MarkDown5 |
|---|---:|---:|---:|---:|---:|
| 04/11/2011 | Sin dato | Sin dato | Sin dato | Sin dato | Sin dato |
| 11/11/2011 | 10.382,90 | 6.115,67 | 215,07 | 2.406,62 | 6.551,42 |
| 18/11/2011 | 6.074,12 | 254,39 | 51,98 | 427,39 | 5.988,57 |
| 26/04/2013 | 2.387,72 | Sin dato | 98,34 | 516,28 | 1.421,63 |

En la última fila, cuatro variables tienen observación y MarkDown2 no. La ausencia de una categoría no autoriza a eliminar las otras cuatro observaciones disponibles.

El CSV también contiene ceros explícitos: **MarkDown2 = 0 en la tienda 10, el 17/08/2012**. Se conserva ese valor tal como fue registrado; no se confunde con el nulo de la tienda 1 del 26/04/2013. El detalle comercial exacto de ese cero continúa sujeto al significado anonimizado de la variable.
'''

alternativas = r'''
### 0.7.2. Alternativas y efecto sobre las fases posteriores

Las siguientes son alternativas para discutir. **No se aplicó un tratamiento nuevo**: se mantiene la decisión aprobada de conservar filas y nulos.

| Alternativa | Uso razonable | Riesgo o costo de interpretación |
|---|---|---|
| Conservar nulos y reportar cobertura | Base histórica y diagnóstico; resúmenes de observaciones conocidas | Un promedio puede basarse en pocas semanas; debe indicar cuántas observaciones lo respaldan. Un total incompleto no representa automáticamente el total real del periodo. |
| Filtrar solo las variables necesarias para cada análisis | Relación CPI–desempleo con pares observados; promociones con cobertura explícita | Se reduce el periodo disponible de ese análisis. No debe retirarse la fila de la base principal ni perder combustible por un MarkDown ausente. |
| Usar el último dato conocido | Huecos cortos, si el negocio acepta estabilidad temporal y se etiqueta como estimación | Repetir abril durante las 13 semanas faltantes supondría que no cambió la economía; puede ocultar variaciones. No se presenta como dato observado. |
| Interpolar entre dos valores conocidos | Huecos interiores y una variable con evolución razonablemente gradual | No resuelve directamente el final faltante de CPI y desempleo: después de julio no existe un valor observado que cierre el intervalo. En predicción, usar información futura sería una fuga de información. |
| Imputar mediana, un modelo u otra estimación | Un análisis futuro que exija entradas completas, con validación y marca de dato estimado | Puede reducir artificialmente la variación o borrar picos promocionales. Con más de la mitad de cada MarkDown ausente, gran parte del resultado dependería del supuesto. En predicción, se ajustaría con datos de entrenamiento. |
| Sustituir por cero | Solo si un diccionario o responsable confirma que el marcador ausente equivale realmente a cero | Aquí esa equivalencia no está probada. Inventaría desempleo cero, niveles CPI inexistentes o promociones nulas. |
| Recuperar la información en una fuente confiable | Si se identifican la zona, el periodo, la metodología y las categorías originales | Los códigos de tienda y la anonimización no permiten enlazar directamente cualquier serie pública; habría que comprobar correspondencia, escala y base del índice. |

**Por qué no eliminar todas las filas incompletas.** En una comprobación de diagnóstico, aplicar esa regla dejaría **2.069 de 8.190 filas** y eliminaría **6.121 (74,74 %)**. Solo permanecerían **70 de las 182 fechas**, entre el 11/11/2011 y el 26/04/2013, con cobertura desigual de tiendas. No se aplicó esa eliminación: cambiaría el histórico y sus promedios, además de incumplir el conteo que debe conservar la tabla de hechos.

**Fase 1 — Base estrella.** Las medidas pueden conservarse como nulas, manteniendo las 8.190 observaciones. Las claves de tienda y fecha no tienen faltantes. Un promedio debe identificar cuántos valores válidos utiliza; un periodo completamente ausente no debe terminar mostrado como una suma cero. Esta advertencia orienta el plan de agregación posterior, sin ejecutar aún el modelo.

**Fase 2 — Presupuesto de combustible.** Los nulos de estas siete variables no afectan directamente la simulación pedida, que utiliza `Fuel_Price`, fecha y tienda. Combustible está completo. Eliminar filas globalmente por ausencia de otras columnas sí reduciría y alteraría su histórico; los cambios y el presupuesto simulado podrían cambiar, sin que podamos anticipar su dirección sin ejecutar la simulación autorizada.

**Fase 3 — Gráficos.** La relación CPI–desempleo contará con **7.605 pares conocidos**, hasta el 26/04/2013. El ranking de desempleo debe explicar que no incluye las últimas 13 semanas y utilizar el mismo periodo para todas las tiendas. Una línea con ausencia no debe unirse como si la observación existiera. Los resúmenes de promociones deben mostrar su cobertura; de otro modo, «menor valor registrado» podría interpretarse erróneamente como «menos actividad promocional».

**Funcionamiento del notebook.** Estos nulos afectan sobre todo la calidad de las conclusiones. En esta base pequeña no hay fundamento para esperar que rellenarlos produzca una mejora importante de velocidad. Las operaciones deben manejar explícitamente la ausencia: algunas omiten nulos al promediar, otras producen un resultado ausente y ciertos algoritmos exigen entradas completas. Es necesario comprobar ese comportamiento antes de añadir un algoritmo, sin rellenar toda la base por anticipado.

**Recomendación para este taller:** mantener la base con nulos y todas sus filas; escoger datos válidos según la pregunta; informar cantidad de observaciones y periodo cubierto; y reservar cualquier imputación para un análisis que la necesite y permita justificarla. La revisión de fechas, conteos y faltantes ya fue confirmada por el estudiante. El tratamiento continúa en discusión y la Fase 1 no está iniciada.
'''

nuevas = []
for id_celda, texto in [("fase0-negocio-nulos", explicacion), ("fase0-alternativas-nulos", alternativas)]:
    nuevas.append({"cell_type": "markdown", "id": id_celda, "metadata": {},
                   "source": textwrap.dedent(texto).strip().splitlines(keepends=True)})
if any(c["id"] in {n["id"] for n in nuevas} for c in nb["cells"]):
    raise RuntimeError("La explicación ya fue incorporada. Editar la existente, no duplicarla.")
posicion = next(i for i,c in enumerate(nb["cells"]) if "## 0.8. Guardar evidencias" in "".join(c["source"]))
nb["cells"][posicion:posicion] = nuevas

for c in nb["cells"]:
    if c["cell_type"] != "markdown":
        continue
    texto = "".join(c["source"])
    texto = texto.replace("La revisión de este último permanece pendiente.",
        "El 6 de diciembre de 2026 el estudiante confirmó la revisión de fechas, conteos y faltantes; el tratamiento de los nulos continúa en discusión.")
    texto = texto.replace("| Fecha | `05/02/2010` se interpreta como 5 de febrero; las observaciones son viernes | Pendiente |",
        "| Fecha | `05/02/2010` se interpreta como 5 de febrero; las observaciones son viernes | Revisión confirmada el 06/12/2026 |")
    texto = texto.replace("| Cobertura | 8.190 filas, 45 tiendas y 182 semanas; primera y última fecha | Pendiente |",
        "| Cobertura | 8.190 filas, 45 tiendas y 182 semanas; primera y última fecha | Revisión confirmada el 06/12/2026 |")
    texto = texto.replace("| Nulos | Seleccionar una columna y comprobar su conteo y periodo de ausencia | Pendiente |",
        "| Nulos | Conteos y distribución de faltantes | Revisión general confirmada el 06/12/2026; no detalló una columna específica |")
    texto = texto.replace("**Cierre:** la Fase 0 está ejecutada y disponible para revisión.",
        "**Cierre:** la Fase 0 está ejecutada; el estudiante confirmó la revisión de fechas, conteos y faltantes. La política de tratamiento continúa en discusión.")
    c["source"] = texto.splitlines(keepends=True)

nb["metadata"]["taller5"]["revision_estudiante"] = {
    "fecha": "2026-12-06", "confirmado": ["fechas", "conteos", "faltantes"],
    "mensaje": "Verifiqué las fechas, los conteos y los faltantes.",
    "tratamiento_nulos": "Explicación ampliada; no se ha autorizado un cambio de política.",
}
nb["metadata"]["taller5"]["estado"] = "Fase 0 ejecutada; controles revisados por el estudiante; política de nulos en discusión"
codigos_despues = json.dumps([c for c in nb["cells"] if c["cell_type"] == "code"], ensure_ascii=False, sort_keys=True)
assert codigos_antes == codigos_despues, "Se modificó una celda de cálculo o su salida."
archivo.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("Explicación incorporada. Código y resultados de ejecución conservados.")
