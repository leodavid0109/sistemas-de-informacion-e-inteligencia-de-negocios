# Plan de Fase 3 — Dos gráficos para la decisión del CFO

**Estado: Fase 3 cerrada expresamente por el estudiante el 6 de diciembre de 2026, después de verificar ambos gráficos y su legibilidad. Fase 4 planificada, pendiente de aprobación y sin ejecutar.**

**Cierre recibido:** «Ya verifiqué los dos gráficos y su legibilidad. Demos por cerrada la Fase 3». No se presume una prueba física en iPad u otros procedimientos no detallados.

**Aprobación recibida:** «Apruebo el plan de la Fase 3. Prepara Matplotlib, genera los dos gráficos, amplía el notebook y actualiza el registro. Muéstrame los resultados para verificarlos antes de pasar a la Fase 4».

Se conserva la planificación previa. Los dos PNG están en `graficos/`, embebidos en el notebook; las evidencias y ajustes se registran en `salidas/fase_3/` y la bitácora.

## Objetivo y antecedentes

Elegir dos de las cuatro preguntas de la guía, justificar los descartes y crear dos gráficos minimalistas, veraces y legibles en iPad. Esta fase aporta al criterio «Diseño minimalista» (17 %) y prepara los argumentos de selección visual que se defenderán en la sustentación.

El estudiante confirmó el 6 de diciembre de 2026 que verificó resultados y controles de la simulación y dio por cerrada la Fase 2. Se registra esa confirmación general sin inventar detalles adicionales de cómo la realizó.

Se conservarán las cifras de las fases cerradas, la semilla 20261206 y la política de nulos. No se recalibrará el modelo para obtener un gráfico más conveniente. Los dos gráficos se integrarán en `Taller_5.ipynb`, formato de informe autorizado en reemplazo del PDF, y se guardarán como imágenes en `graficos/`.

## Paso 1. Elegir dos preguntas con criterio de negocio

| Pregunta de la guía | Decisión propuesta | Argumento |
|---|---|---|
| ¿Cómo evolucionó Fuel_Price en el tiempo? | Elegir: gráfico de líneas | Muestra el histórico del costo unitario y el último precio usado como punto de partida. Aporta contexto a la decisión de presupuesto. |
| ¿Cómo se distribuye el costo anual simulado y dónde queda el presupuesto ingenuo? | Elegir: histograma | Responde directamente cuánto riesgo tiene el presupuesto y dónde se ubica la recomendación con 90 % de cobertura. |
| ¿Existe relación entre Unemployment y CPI? | Descartar de esta vista | Es una exploración del entorno económico, sin respuesta directa al monto del presupuesto de combustible. Además, ambas variables carecen del tramo final del histórico. |
| ¿Cuáles son las cinco tiendas con mayor desempleo promedio? | Descartar de esta vista | Es relevante para priorización territorial y comercial, pero no determina el presupuesto de combustible de la flota. Con dos espacios, se priorizan el costo y su riesgo. |

Los descartes se refieren a esta pantalla y su decisión; no afirman que las otras preguntas carezcan de valor. La línea histórica tampoco demuestra por sí sola que sus patrones continuarán ni valida automáticamente los supuestos de la simulación.

## Paso 2. Preparar fuentes y controles de coherencia

- Usar `salidas/fase_2/serie_combustible_semanal.csv` para la línea: 182 precios promedio, cada uno respaldado por 45 tiendas, de febrero de 2010 a julio de 2013.
- Usar `salidas/fase_2/costos_anuales.csv` para el histograma: los 10.000 costos ya verificados.
- Leer el resumen de simulación y contrastar con los costos las referencias de presupuesto, P90 y probabilidades. No estimar porcentajes a partir del área visual de las barras.
- Mantener presupuesto ingenuo US$9.709.555,56, recomendado US$10.999.100,00, 79,41 % de sobrecosto del ingenuo y 90 % de cobertura del recomendado. Los datos guardados conservan más precisión que las etiquetas.
- No eliminar extremos, filtrar escenarios, suavizar la serie, reemplazar nulos o generar una simulación diferente para el diseño.

## Paso 3. Diseñar el gráfico de líneas

**Pregunta:** ¿cómo evolucionó el precio promedio del combustible?

- Eje horizontal: fechas reales ordenadas del histórico, con pocas marcas temporales legibles.
- Eje vertical: precio promedio en US$ por galón.
- Una línea azul corporativa, sin suavizado y sin líneas adicionales por tienda.
- Destacar únicamente el último precio P0 con un punto de acento y etiqueta directa; explicar su papel en el modelo.
- Usar eje vertical desde cero en esta propuesta para mostrar claramente la magnitud del precio. Las líneas no tienen la misma obligación de cero que las barras, pero esta elección evita amplificar la variación en la comparación presentada.
- Título claro y nota breve que identifique el periodo y el promedio de 45 tiendas; no presentarlo como precio actual del mercado.

Se conservarán los 182 puntos y sus fechas; no se recortarán máximos o mínimos ni se mezclará la evolución histórica con trayectorias futuras en el mismo gráfico.

## Paso 4. Diseñar el histograma de costo anual

**Pregunta:** ¿qué tan arriesgado es el presupuesto y dónde queda la recomendación?

- Eje horizontal: costo anual simulado, en millones de US$, con formato numérico claro.
- Eje vertical: número de escenarios, comenzando en cero.
- Propuesta inicial: 40 intervalos de igual ancho que cubran todos los costos. El número de intervalos se documentará; cualquier ajuste será visual y no alterará datos o métricas.
- Barras de un solo color base, sin bordes decorativos. No colorear segmentos para sugerir probabilidades aproximadas desde intervalos cortados por un presupuesto.
- Presupuesto ingenuo: referencia vertical discontinua, con etiqueta directa.
- Presupuesto recomendado: referencia vertical de acento, con etiqueta directa. Se usará una sola marca para el P90 redondeado; su diferencia inferior a un dólar no justifica dos líneas visualmente indistinguibles.
- Indicar 79,41 % de sobrecosto del ingenuo y 90 % de cobertura del recomendado como cifras calculadas sobre los escenarios individuales.
- Mostrar el rango completo; el eje horizontal no tiene que empezar en cero, porque representa la posición de los intervalos y no la longitud que codifica las frecuencias. Las alturas sí se leerán desde cero.
- Identificar 10.000 escenarios, 52 semanas y consumo fijo, con una nota breve de que la cobertura depende de los supuestos del modelo.

Las etiquetas podrán abreviar importes a millones por legibilidad; el notebook y las notas mantendrán los valores exactos. No se confundirá P90 con P95 ni una cobertura simulada con certeza real.

## Paso 5. Aplicar la Regla de Oro Tufte

Instrucción de diseño que se aplicará explícitamente:

> Aplica los principios de Edward Tufte: elimina cuadrículas, quita los bordes superior y derecho, usa un solo color corporativo (y un color de acento solo para lo que quiero destacar), etiquetas directas en lugar de leyendas, ejes que empiecen en cero cuando uses barras, y letra legible en la pantalla de un iPad.

Propuesta de estilo:

- Fondo blanco; azul corporativo `#1F4E79` como color base y ámbar `#D97706` como acento. Textos y ejes en tonos neutros legibles.
- Sin cuadrículas, 3D, sombras, degradados, dobles ejes o leyendas reemplazables por etiquetas directas.
- Mismo tamaño horizontal y estilo en ambas imágenes. Títulos aproximadamente 16–18 puntos y etiquetas principales al menos 14 puntos; ajustar el espacio antes de reducir letras.
- Composición horizontal, compatible con la revisión de ambos gráficos en una vista de iPad; revisar a un tamaño representativo cercano a 1024 píxeles de ancho.
- Unidades, redondeo y fuente visibles, sin sobrecargar el área de datos.

## Paso 6. Herramienta, reproducibilidad y preparación

Usar Matplotlib desde Python para que el código de los gráficos quede dentro del notebook y puedan regenerarse localmente y en Colab. En la planificación se comprobó que no estaba instalado. Tras la aprobación se preparó Matplotlib 3.11.2 y sus dependencias faltantes dentro del proyecto y se añadió a `requirements.txt`, sin reemplazar numpy o pandas. No se instaló nada antes de aprobar.

La ejecución conservará las opciones de acceso local y Colab. No se usará una imagen generada por IA como sustituto de una representación numérica de los datos. Si existe una limitación técnica que obligue a cambiar la herramienta, se informará antes de sustituir el procedimiento propuesto.

## Paso 7. Revisar integridad gráfica y legibilidad

Controles numéricos y de diseño:

1. Línea con 182 fechas y precios coincidentes con la serie verificada, sin orden incorrecto ni suavizado.
2. Histograma con frecuencias que sumen exactamente 10.000, intervalos iguales y sin costos excluidos.
3. Referencias de presupuesto y porcentajes coincidentes con los cálculos de Fase 2, antes del redondeo de etiquetas.
4. Alturas de barras proporcionales a las frecuencias, eje vertical desde cero y ausencia de transformaciones que exageren diferencias. No atribuir un factor de mentira numérico sin una comprobación que lo sustente.
5. Fondo, colores, bordes, cuadrícula, unidades, etiquetas y tamaños de letra conformes con la propuesta.
6. Abrir las imágenes exportadas y revisar visualmente etiquetas cortadas o superpuestas, contraste, escala y lectura al tamaño previsto; corregir e inspeccionar de nuevo si hace falta.
7. Ejecutar el notebook desde cero y comprobar que mantiene las cifras y genera las mismas representaciones a partir de los datos y parámetros documentados.
8. Presentar ambos gráficos al estudiante para su verificación y cierre. Las comprobaciones visuales del asistente no se registrarán como verificaciones personales del estudiante.

## Entregables previstos de la ejecución aprobada

1. `graficos/01_evolucion_combustible.png`.
2. `graficos/02_riesgo_presupuesto.png`.
3. `Taller_5.ipynb`, ampliado con exactamente los dos gráficos elegidos, explicación de su tipo, lectura de negocio y justificación de los dos descartes.
4. `salidas/fase_3/`, con frecuencias del histograma y controles y parámetros de diseño para auditar las imágenes.
5. README, dependencias, bitácora y registro del chat actualizados, incluyendo ajustes reales de diseño, modelo identificable, tiempo y preguntas.

## Límites y aprobación

La aprobación recibida autoriza crear estos dos gráficos, preparar la dependencia de representación y ampliar el informe con sus argumentos y verificaciones. No modifica el modelo de datos, el método de simulación, sus parámetros o la política de nulos. No se redactó el pitch de Fase 4, la metacognición de Fase 5 ni las respuestas de comprobación individual.

**Pregunta de aprobación:** ¿Apruebas el plan de la Fase 3 para crear la línea histórica del combustible y el histograma del costo anual, con los criterios Tufte descritos y Matplotlib como herramienta?
