# Bitácora de supervisión — Taller 5

**Herramienta:** Codex en lugar de Antigravity, siguiendo planificación, aprobación, ejecución y revisión. La variante exacta del modelo no está expuesta; la identificación disponible es Codex, basado en GPT-6.

El estudiante comunicó autorización para entregar el informe como notebook en reemplazo del PDF. El registro de la conversación se conserva por separado en `registro_chat.md`.

## Fase 0 — Ingesta y calidad

### Solicitud y aprobación

- **Plan previo:** `plan_fase_0.md`, presentado antes de la ejecución.
- **Aprobación expresa del estudiante:** «Apruebo el plan de la Fase 0. Procede a crear y ejecutar esa sección del notebook, mantén actualizado el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 1».
- **Ampliación autorizada:** dos vías de acceso a los datos, Colab/Drive tomando como referencia el Taller 4 y lectura local, con esta última seleccionada.
- **Fecha:** 3 de diciembre de 2026, America/Bogota.
- **Alcance:** solo la Fase 0. No se ejecutó el modelo estrella, la simulación o los gráficos finales.

### Qué propuso e hizo Codex

1. Crear `Taller_5.ipynb` con un selector de origen, explicación, código y evidencias.
2. Conservar una copia textual en memoria y preparar una tabla con tipos correctos sin alterar el CSV.
3. Verificar encabezados, conversiones, fechas, cobertura semanal, unicidad y festivos.
4. Examinar faltantes por columna, año, mes y tienda.
5. Conservar nulos y todas las filas; no imputar ni eliminar observaciones.
6. Guardar nueve tablas de diagnóstico y un resumen JSON, con las instrucciones de reproducción.

### Evidencias obtenidas por el asistente

| Control | Resultado |
|---|---|
| Estructura | 8.190 filas y 12 columnas |
| Cobertura | 45 tiendas y 182 semanas por tienda |
| Periodo | 2010-02-05 a 2013-07-26 |
| Lectura de `05/02/2010` | 5 de febrero de 2010 |
| Día de observación | Todas las filas corresponden a viernes |
| Duplicados adicionales tienda-fecha | 0 |
| Saltos semanales distintos de 7 días | 0 |
| Festivos contradictorios entre tiendas para una fecha | 0 |
| Conversiones numéricas inválidas o no finitas | 0 |
| Filas retiradas o imputadas | 0 |
| Faltantes de combustible | 0 |

**Faltantes detectados:** MarkDown1: 4.158 (50,77 %); MarkDown2: 5.269 (64,33 %); MarkDown3: 4.577 (55,89 %); MarkDown4: 4.726 (57,70 %); MarkDown5: 4.140 (50,55 %); CPI y Unemployment: 585 cada una (7,14 %). Las otras columnas están completas.

**Concentración temporal:** CPI y desempleo están ausentes en todas las tiendas durante las 13 semanas del 3 de mayo al 26 de julio de 2013. Las cinco categorías promocionales carecen de datos antes del 11 de noviembre de 2011: son 4.140 registros. Después persisten faltantes en varias categorías, con diferencias entre tiendas. MarkDown5 está completo desde su primera observación.

**Decisión de calidad:** conservar nulos en lugar de ceros, sin prolongar indicadores ni borrar filas. Eliminar cualquier fila incompleta dejaría solo 2.069 y retiraría 6.121; ese cálculo se usó para ilustrar el impacto, no para transformar la base.

**Integridad de los originales:** se contrastaron al cierre las huellas del CSV y del cuaderno de apoyo con las tomadas al inicio; ambos permanecen sin cambios. El notebook también comprueba el CSV antes y después de cada ejecución.

**Reproducibilidad comprobada por Codex:** las 16 celdas de código se ejecutaron desde un proceso limpio, sin errores ni advertencias guardadas. Los 14 controles estructurales cumplen. El diagnóstico fue idéntico al ejecutar desde la carpeta superior y desde Taller 5. Se contrastaron conteos, fechas y nulos mediante una lectura independiente del CSV, se reconciliaron los totales mensuales y se comprobó que una ruta manual incorrecta produce un error explícito. La última ejecución completa tardó 0,968 segundos; el registro del chat distingue este dato del tiempo de preparación y revisión.

**Huellas SHA-256 contrastadas:**

- CSV: `4a95fb9cde1ad7239b52065d2ce578a057a407ef3c49ab2a95bae4253df8ba88`.
- Cuaderno de apoyo original: `3e44f18d77053bd702ffe2fca163201ccced1ccf9d3cbae797d997730af1d502`.

### Correcciones y límites registrados

- Se corrigió la interpretación demasiado amplia de una advertencia de la guía: la presencia de fechas válidas de mayo no indica, por sí sola, que día y mes estén invertidos.
- En la primera ejecución de preparación se detectó un error de construcción de una cadena de texto con salto de línea. Codex corrigió el generador y repitió todas las celdas desde cero. No se atribuye esta corrección al estudiante ni se inventa un rechazo suyo.
- El entorno de preparación no incluye un kernel Jupyter. La evidencia guardada corresponde a ejecución real secuencial de las celdas Python en un proceso limpio; no a una prueba de la interfaz de Jupyter.
- La lectura local fue ejecutada. La alternativa Colab fue preparada, pero no se solicitó ni se probó autenticación con Google.
- No se identifican causas de los nulos que el archivo no demuestre. El diagnóstico establece disponibilidad, no causalidad.

### Verificación personal del estudiante

**Confirmación recibida el 6 de diciembre de 2026:** «Verifiqué las fechas, los conteos y los faltantes». Se registra su declaración sin atribuirle comprobaciones adicionales o una columna específica que no haya mencionado. Solicitó ampliar la explicación de los nulos antes de continuar.

| Comprobación solicitada | Evidencia sugerida | Confirmación del estudiante |
|---|---|---|
| Fecha y viernes | Sección 0.5 del notebook y fecha textual original | Revisión confirmada el 06/12/2026 |
| Cobertura | Tabla de controles, 8.190 filas / 45 tiendas / 182 semanas | Revisión confirmada el 06/12/2026 |
| Faltantes | Sección 0.6 y tablas CSV del diagnóstico | Revisión general confirmada el 06/12/2026; no detalló una columna |
| Política de conservación | Sección 0.7 y justificación de no usar ceros | Confirmada por el estudiante el 06/12/2026 |

### Estado

Fases 0–3 cerradas expresamente por el estudiante el 6 de diciembre de 2026. Fase 4 en práctica: pregunta 1 respondida correctamente y comprobada; pregunta 2 pendiente. No hay ensayo cronometrado o sustentación real reportados. Las capturas de los planes aprobados siguen pendientes de incorporación como evidencia de entrega; los planes y aprobaciones textuales están conservados.

### Ampliación sobre nulos — 6 de diciembre de 2026

Se incorporaron al notebook las secciones 0.7.1 y 0.7.2, con definición de CPI, desempleo y MarkDown1–5, muestras del archivo, alternativas y efectos sobre base estrella, simulación y gráficos. Se consultó la [descripción de datos de la competencia original de Walmart en Kaggle](https://www.kaggle.com/c/walmart-recruiting-store-sales-forecasting/data) para confirmar que los MarkDown están anonimizados y su disponibilidad comienza en noviembre de 2011.

Se verificó un cero real en MarkDown2 (tienda 10, 17/08/2012) y un nulo en la misma variable (tienda 1, 26/04/2013), sin convertir uno en otro. Se calculó únicamente como diagnóstico que eliminar todas las filas incompletas reduciría el histórico a 2.069 filas y 70 fechas (74,74 % de filas perdidas). No se alteró la base ni se aplicaron las alternativas descritas.

Se comprobó que las celdas de código y sus salidas guardadas permanecieron idénticas al añadir la explicación. El CSV conserva su huella original. No se ejecutó ninguna fase nueva ni se modificó el presupuesto, que sigue pendiente de Fase 2.

### Cierre confirmado — 6 de diciembre de 2026

El estudiante indicó: «mantengamos los nulos como recomiendas y demos por cerrada la Fase 0». También estableció que se podría evaluar en el futuro si resulta favorable estimar CPI y Unemployment según sus cambios, mientras los MarkDown deben permanecer tal como están.

Se registra la conservación de nulos como decisión final de esta fase. La posibilidad de estimaciones futuras no constituye aprobación para imputar ahora ni para sustituir el histórico original. Los MarkDown mantienen valores, signos, ceros y faltantes.

## Fase 1 — Plan aprobado y ejecución

Se presentó un plan para construir `bi.db` con SQLite: Dim_Calendario, Dim_Tienda preparada para SCD tipo 2 y Fact_Macro_Tienda. Incluye controles de conteo, claves externas, vigencia, fidelidad de medidas y nulos, reproducibilidad y explicación de arquitectura y aditividad.

Durante la planificación previa solo se comprobó que SQLite estaba disponible en Python y que no existía una base `bi.*` del proyecto. La construcción comenzó después de recibir la aprobación que se registra a continuación.

### Solicitud y aprobación

- **Plan previo:** `plan_fase_1.md`.
- **Aprobación expresa:** «Apruebo el plan de la Fase 1. Procede a construir la base SQLite y ampliar el notebook, mantén actualizado el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 2».
- **Fecha:** 6 de diciembre de 2026, America/Bogota.
- **Modelo identificable:** Codex, basado en GPT-6; variante exacta no expuesta.
- **Alcance:** solo modelo estrella, explicación de arquitectura y agregación de Fase 1. Sin imputación y sin simulación.

### Ejecución realizada

Se amplió el notebook con 23 celdas de Fase 1, incluidas 12 celdas de código. El cuaderno completo tiene 58 celdas, de las cuales 28 son de código. Se construyó `bi.db` con SQLite 3.53.1, mediante generación en memoria, validación y publicación desde un archivo temporal dentro del proyecto.

Dim_Calendario contiene los viernes observados y una clave AAAAMMDD. Dim_Tienda usa claves generadas por SQLite, código original y vigencias con fin exclusivo; tiene una versión inicial por tienda. Fact_Macro_Tienda usa clave compuesta de tienda y fecha y las nueve medidas originales. Se habilitaron claves externas y restricciones de unicidad y de vigencias no superpuestas.

La carga actual reconstruye la instantánea inicial; no inventa regiones, formatos o mudanzas ni implementa un detector de cambios que la fuente no contiene. El ejemplo de historia vinculado al problema «Madrid» es explícitamente hipotético y no se cargó a la base. La primera fecha de vigencia significa comienzo de cobertura, no apertura real de la tienda.

### Evidencias obtenidas por Codex

| Comprobación | Resultado |
|---|---:|
| Filas Dim_Calendario | 182 |
| Filas Dim_Tienda | 45 |
| Filas Fact_Macro_Tienda | 8.190 |
| Controles satisfactorios | 18 de 18 |
| Hechos sin tienda o calendario | 0 |
| Duplicados tienda-fecha | 0 |
| Hechos fuera de vigencia | 0 |
| Vigencias solapadas o inválidas | 0 |
| Diferencias en medidas o patrón de nulos | 0 |
| Agregados mensuales contrastados | 17.010 |

Las ocho tablas de evidencia y tres archivos SQL se guardaron en `salidas/fase_1/`, junto con su resumen JSON. Los resúmenes mensuales aplican promedio a las cuatro medidas no aditivas y suma separada a cada MarkDown según la actividad, con conteo de valores válidos y semanas esperadas. Existen 5.189 resultados sin datos y 926 parciales, identificados explícitamente; los primeros conservan un nulo y no se convierten a cero.

### Revisión independiente y repetición

Se contrastó directamente el CSV original con la base mediante biblioteca estándar: 8.190 observaciones, 49.670 valores conocidos y 24.040 nulos de las medidas. Los 17.010 resultados mensuales se contrastaron con aritmética decimal del origen. Ningún valor o patrón de nulos presentó diferencias fuera de las tolerancias documentadas.

Se repitió el notebook completo desde un proceso limpio en la carpeta Taller 5. Su contenido lógico y resumen fueron idénticos a la ejecución desde la carpeta superior, sin duplicados. La última ejecución completó las 28 celdas de código en 1,619 segundos, sin errores ni advertencias guardadas. El tiempo de preparación se registra por separado en `registro_chat.md`.

En copias en memoria se comprobó el rechazo de claves externas inexistentes, grano duplicado, clave nula, vigencia invertida, solapamientos al insertar y actualizar y clave de calendario contradictoria. También se aceptaron dos versiones no superpuestas en una copia y se comprobó que el control temporal detecta hechos que requerirían reasignación al cambiar una vigencia. Estas pruebas no alteraron la base publicada.

Se conservan las huellas originales del CSV y del cuaderno de apoyo. El entorno no dispone de kernel Jupyter; las salidas proceden de ejecución real de celdas Python en proceso limpio. No se probó autenticación en Colab.

### Ajustes y decisiones de supervisión

- Se actualizó el mensaje reproducible de cierre de Fase 0 para que las nuevas ejecuciones no volvieran a presentarla como pendiente; no se cambió su análisis numérico.
- Las vigencias y sus intervalos se documentaron expresamente. La generación de claves se distingue de una posible coincidencia numérica inicial entre tienda_sk y store_id.
- La decisión de arquitectura se redactó en exactamente dos párrafos; la explicación detallada y las muestras se encuentran en las secciones previas.
- No se imputaron CPI ni desempleo y no se modificaron MarkDown. No se registran correcciones personales del estudiante ni revisiones que no haya comunicado.

### Verificación personal y estado

**Cierre recibido el 6 de diciembre de 2026:** «Ya verifiqué las tablas y los conteos de bi.db en VS Code. Demos por cerrada la Fase 1». Se registra la revisión de tablas y conteos y su cierre global; no se le atribuye una revisión específica de vínculos, fidelidad, claves o agregación que no haya comunicado. Las salidas de ejecución que indican revisión pendiente corresponden al momento anterior a esta confirmación.

## Fase 2 — Plan aprobado y ejecución

Por solicitud del estudiante se preparó `plan_fase_2.md` y su resumen documental en el notebook. El plan propone una serie de 182 precios promedio semanales desde SQLite, 181 cambios históricos, presupuesto ingenuo y 10.000 trayectorias futuras de 52 semanas con semilla 20261206. El consumo de 50.000 galones semanales corresponde a toda la flota.

La simulación usaría cambios decimales, seleccionados de manera independiente y con reemplazo y acumulados multiplicativamente. P0 solo sería el precio inicial; el costo abarcaría las semanas futuras 1 a 52. Se presentarían media, P5, P50, P95, P90 y probabilidad de sobrecosto, con recomendación basada en P90, cobertura empírica y supuestos explícitos.

Se propusieron controles de dimensión, precios, acumulación, costos, orden de percentiles, repetibilidad y conservación de la fuente. La fase no incluye imputaciones o gráficos finales. La base, las celdas de código y las salidas ejecutadas se conservaron sin cambios al actualizar la documentación. No se calculó P0, presupuesto ni escenarios en esta intervención.

**Estado de esa planificación:** aprobación pendiente en aquel momento. La autorización posterior y los resultados se documentan a continuación.

### Aprobación y alcance

El estudiante indicó el 6 de diciembre de 2026: «Apruebo el plan de la Fase 2. Ejecuta la simulación con la semilla 20261206, amplía el notebook, actualiza el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 3».

Se mantuvo el alcance: 10.000 escenarios de 52 semanas, 50.000 galones semanales para toda la flota, remuestreo independiente con reemplazo de cambios históricos y acumulación multiplicativa. No se imputaron otras variables ni se generaron gráficos de Fase 3.

### Datos de calibración y ejecución

- Fuente: promedio semanal de las 45 tiendas obtenido del modelo estrella.
- 182 precios semanales, del 05/02/2010 al 26/07/2013, y 181 cambios.
- Precio inicial: US$3,7344444444444447 por galón, último promedio semanal.
- Promedio de cambios: 0,1852164815 % por semana.
- Desviación muestral de cambios: 1,3882226792 puntos porcentuales.
- Cambio mínimo: −3,0383842173 %; máximo: 5,7032563352 %.
- Generador PCG64 con semilla 20261206; numpy 2.3.5 y Python 3.12.16.
- P0 es solo el punto de partida; se suman los costos posteriores de semanas 1–52.

### Resultados comprobados por Codex

| Indicador | Resultado |
|---|---:|
| Presupuesto ingenuo | US$9.709.555,56 |
| Costo anual promedio | US$10.206.205,35 |
| P5 | US$9.270.852,67 |
| P50 | US$10.170.267,94 |
| P90 | US$10.999.099,90 |
| P95 | US$11.264.038,28 |
| Presupuesto recomendado | US$10.999.100,00 |
| Probabilidad de superar el ingenuo | 79,41 % (7.941 de 10.000) |
| Cobertura del recomendado | 90 % (9.000 de 10.000) |
| Probabilidad de superar el recomendado | 10 % (1.000 de 10.000) |
| Controles satisfactorios de Fase 2 | 30 de 30 |

P90 usa interpolación lineal y se redondeó hacia arriba al dólar entero para la recomendación, con incremento de US$0,0986032765. Su cobertura se calculó sobre el importe recomendado. La comparación con el ingenuo es estricta (`costo > presupuesto`). La cifra recomendada agrega US$1.289.544,44 frente al ingenuo; representa cobertura dentro del modelo, no una garantía de gasto real.

### Evidencias y revisión independiente

Se añadieron 23 celdas de Fase 2 al notebook, de las cuales 11 son de código. El informe acumula 81 celdas y 39 de código. Se guardaron ocho CSV, la consulta de la serie, el resumen JSON y un NPZ con precios, costos, cambios e índices de muestreo.

Los controles incluyen dimensiones, cobertura histórica, precios positivos, percentiles, probabilidades, recálculo por bucle de tres trayectorias, caso de cambios cero, repetición exacta y conservación de la fuente. La simulación solo leyó la base.

La comprobación independiente reconstruyó los 182 promedios desde el CSV mediante aritmética decimal y contrastó los 181 cambios. Recalculó las 10.000 trayectorias completas mediante bucles, incluidos sus 520.000 precios y costos, y verificó percentiles y probabilidades sin depender del cálculo vectorizado original. La máxima diferencia de costo fue US$0,0000000298023224, menor a la tolerancia de US$0,000001.

Una segunda ejecución completa desde proceso limpio produjo exactamente los mismos índices, precios y costos y el mismo resumen. Se completaron 39 celdas de código en 2,012 segundos, sin errores ni advertencias guardadas. Los controles de Fases 0 y 1 siguen cumpliendo; el CSV, el cuaderno original y la base conservaron sus huellas durante la comprobación.

### Supuestos, ajustes y límites

Se documentaron representatividad del histórico 2010–2013, independencia y estabilidad de cambios, consumo fijo y promedio simple como aproximación al precio de la flota. No se añadió reversión a la media, estacionalidad, cotas de precio ni otro periodo de calibración. La cifra debe leerse bajo esos supuestos.

Se actualizaron mensajes de estado de Fase 1 para respetar el cierre comunicado por el estudiante, sin cambiar la construcción ni los datos del modelo. El entorno ejecutó las celdas Python secuencialmente; no se probó la interfaz de un kernel Jupyter o la autenticación de Colab. No se inventan verificaciones o correcciones personales del estudiante.

### Verificación personal y estado

**Confirmación del estudiante, 6 de diciembre de 2026:** «Ya verifiqué los resultados y controles de la simulación. Demos por cerrada la Fase 2». Se registra su revisión general y cierre, sin atribuirle un recálculo independiente, repetición personal u otros procedimientos que no detalló. Fase 2 cerrada.

## Fase 3 — Plan aprobado y ejecución

Se preparó `plan_fase_3.md` con dos preguntas propuestas: evolución histórica de Fuel_Price mediante una línea y distribución del costo anual mediante un histograma. Ambas apoyan la decisión de presupuesto del CFO. Se propone dejar fuera la relación CPI–desempleo y el ranking territorial, con argumentos de negocio por la limitación de dos espacios.

El diseño propone azul corporativo y acento ámbar, etiquetas directas, eliminación de cuadrículas y bordes innecesarios, ausencia de 3D y revisión de legibilidad en iPad. Se conservarán los datos de las fases cerradas y se comprobarán los 182 precios y 10.000 costos antes de representarlos. El histograma cubrirá todos los escenarios, con 40 intervalos iguales inicialmente, referencia del ingenuo y del recomendado y porcentajes calculados sobre los costos individuales.

Se propone Matplotlib como dependencia del notebook. La comprobación de disponibilidad indicó que no está instalado en el entorno de preparación; no se instaló nada en esta planificación. La preparación de esa dependencia se incluye en el plan sometido a aprobación.

Durante esa planificación no se generaron gráficos, ejecutaron celdas de Fase 3 o modificaron parámetros. La ejecución posterior aprobada se documenta a continuación.

### Aprobación y preparación

El estudiante aprobó el 6 de diciembre de 2026: «Apruebo el plan de la Fase 3. Prepara Matplotlib, genera los dos gráficos, amplía el notebook y actualiza el registro. Muéstrame los resultados para verificarlos antes de pasar a la Fase 4».

Se preparó Matplotlib 3.11.2 dentro de `_revision/dependencias`, junto con contourpy 1.4.0, cycler 0.12.1, fonttools 4.69.1, kiwisolver 1.5.1 y pyparsing 3.3.3. No se reemplazaron numpy 2.3.5 o pandas 3.0.1.

La búsqueda inicial de paquetes no encontró distribuciones porque el entorno tenía `PIP_NO_INDEX` activo. La descarga autorizada desde PyPI completó la instalación local. Algunos archivos conservaron permisos de la carpeta temporal y Python no podía leerlos; se restauraron los permisos heredados únicamente dentro de las dependencias instaladas, verificando su ruta antes del ajuste. Después Matplotlib importó correctamente con Agg. No se cambió el entorno de bibliotecas integrado ni se alteraron los datos.

### Gráficos y criterio de selección

Se generaron exactamente dos gráficos para la entrega:

1. `graficos/01_evolucion_combustible.png`: línea con 182 promedios semanales, eje US$/galón desde cero, último precio P0 destacado en ámbar y fechas de 2010–2013 explícitas.
2. `graficos/02_riesgo_presupuesto.png`: histograma con 10.000 costos, 40 intervalos iguales y eje de frecuencias desde cero. Incluye referencias del presupuesto ingenuo y recomendado, riesgo de 79,41 % del ingenuo y 90 % de cobertura del recomendado.

Se eligieron estas dos preguntas por su relación directa con el presupuesto del CFO. Se descartaron de esta vista relación CPI–desempleo y ranking territorial, con argumentos de negocio conservados en 3.1 del notebook. No se atribuye falta de utilidad general a esas preguntas.

Ambos PNG usan fondo blanco, azul corporativo y acento ámbar, textos y ejes neutros, etiquetas directas, sin cuadrícula, leyenda o bordes superior y derecho. Cada imagen mide 2048 × 768 píxeles y se presenta embebida a 1024 píxeles de ancho. Las etiquetas principales son de al menos 14 puntos; las notas de fuente usan 12,5.

### Revisión, ajuste y evidencias

La primera exportación mostró que la referencia ingenua azul perdía contraste sobre las barras azules. Codex la ajustó a un tono neutro oscuro discontinuo con intersticios blancos, manteniendo el acento para el recomendado. Se volvió a ejecutar y se inspeccionó la vista conjunta de 1024 × 768. No hubo una corrección atribuida al estudiante.

Se verificaron 41 controles numéricos y de estilo, todos satisfactorios. La línea conserva fechas y precios; las barras suman 10.000 escenarios y cubren todos los extremos; las referencias y porcentajes coinciden con Fase 2. La variación relativa de alturas desde cero frente a frecuencias produce un factor geométrico de 1,0000000000000244, cercano a 1. Este control se limita a la proporcionalidad geométrica del histograma.

Se guardaron `frecuencias_histograma.csv`, `controles_graficos.csv` y `resumen_graficos.json`. El notebook contiene exactamente dos salidas PNG embebidas, idénticas a los archivos exportados. El ejecutor de revisión se amplió para capturar esa representación estándar, sin exigir una interfaz Jupyter.

La comprobación independiente contó las frecuencias mediante intervalos y búsqueda de posición, sin reutilizar numpy.histogram, y confirmó los 10.000 escenarios. Revisó 15 textos del gráfico de líneas y 18 del histograma: sin texto cortado o superpuesto. Para inspeccionar las figuras cerradas se recreó su canvas Agg, porque Matplotlib 3.11 libera el canvas al cerrar; este ajuste afectó solo al verificador.

La repetición completa produjo PNG idénticos y completó las 45 celdas de código en 3,137 segundos, sin errores ni advertencias. Los controles anteriores siguen cumpliendo y las fuentes se conservaron. Se inspeccionaron las imágenes completas y una representación a 1024 × 768; no se declara una prueba física en iPad.

### Estado y verificación personal

El estudiante confirmó el 6 de diciembre de 2026: «Ya verifiqué los dos gráficos y su legibilidad. Demos por cerrada la Fase 3». Se registra esa revisión y el cierre global, sin atribuirle detalles de controles específicos o una prueba física en iPad que no haya mencionado. Fase 3 cerrada.

## Fase 4 — Preparación aprobada y práctica en curso

Se preparó `plan_fase_4.md` para elaborar una ficha de respaldo con las cifras existentes, un esquema oral orientativo de 80 segundos y un resumen del pitch en el notebook. Se propone organizar la intervención en decisión y riesgo, elección y descarte de gráficos y un supuesto que podría fallar.

La preparación propuesta incluye localizar fragmentos reales de SQL, remuestreo, acumulación, costos y percentiles y plantear preguntas de práctica una a una. El estudiante formularía primero su explicación o predicción, antes de la retroalimentación o una comprobación aislada que no altere la entrega.

Se distinguirán materiales preparados, ensayo personal y sustentación real ante el profesor. No se registra una duración observada de práctica, respuesta, presentación o evaluación que no haya ocurrido. Las preguntas de comprensión individual siguen reservadas al estudiante y Fase 5 no está iniciada.

Durante aquella planificación solo se actualizaron el cierre y el plan documental; no se desarrolló todavía el pitch o la práctica. La autorización posterior y los materiales se documentan a continuación.

### Aprobación y materiales preparados

El estudiante aprobó el 6 de diciembre de 2026: «Apruebo el plan de la Fase 4. Prepara el resumen del pitch y la guía de defensa del código en el notebook, actualiza el registro y comencemos la práctica con una pregunta a la vez».

Se añadieron 13 celdas Markdown: aprobación y alcance; ficha de cifras; estructura orientativa de 80 segundos; resumen del pitch en dos párrafos; mapa de navegación; consulta SQL; función real de simulación; cálculo de métricas; claves e historia; histograma; dinámica de práctica; pregunta 1 y estados de ensayo. El notebook acumula 110 celdas y conserva 45 de código.

La ficha y el resumen utilizan el resumen de Fase 2: recomendado US$10.999.100,00, cobertura 90 %, sobrecosto 10 %, ingenuo US$9.709.555,56 y sobrecosto del ingenuo 79,41 %. Se distingue el importe exacto de su abreviatura oral y se mantiene explícita la dependencia del modelo y sus supuestos.

La guía copia fragmentos reales de las celdas del notebook mediante lectura y análisis de su fuente. Incluye consulta del promedio, función de remuestreo y acumulación, costos, percentiles, claves y barras del histograma. Explica entradas, salidas y significado de filas, columnas y unidades. No se sustituyó el programa por ejemplos ajenos al proyecto.

Se verificó que las 45 celdas de código y sus salidas, incluidos los PNG embebidos, permanecieran idénticas. Se contrastaron las huellas de base, CSV, resumen de simulación, costos, trayectorias y gráficos. No se repitió la simulación, no se instalaron bibliotecas ni se ejecutó una prueba del cambio hipotético.

### Práctica — pregunta 1

Fragmento real en 2.5: `costos = precios.sum(axis=1) * float(consumo)`.

**Pregunta a plantear al presentar la preparación:** si el consumo semanal de toda la flota subiera de 50.000 a 55.000 galones, manteniendo las mismas trayectorias de precios y el criterio P90, ¿qué efecto tendría sobre el presupuesto recomendado?

- Respuesta recibida: «El presupuesto recomendado aumentaría un 10 %, porque el consumo sube de 50.000 a 55.000 galones y los precios simulados no cambian. Sería aproximadamente US$12.099.010. ¿Es correcto?».
- Retroalimentación: correcta; el costo y el P90 escalan con el consumo si las trayectorias de precios se mantienen.
- Comprobación aislada posterior al intento: 10.000 costos recalculados en memoria con 55.000 galones y precios guardados. Nuevo P90 hipotético US$12.099.009,891536396; recomendado hipotético US$12.099.010 al redondear hacia arriba al dólar entero.
- Evidencia: `_revision/comprobacion_practica_fase4_pregunta1.json`. Los datos, presupuestos y gráficos oficiales se conservaron, sin generar nuevos precios.
- Pregunta 2: respondida y revisada correctamente; véase su registro posterior.
- Ensayo cronometrado: no reportado.
- Sustentación real y evaluación del profesor: no reportadas.

Se recibió una respuesta propia antes de comprobar y explicar el cambio. El acierto registrado corresponde a esta práctica, no a la evaluación del profesor. Fase 4 sigue en práctica; Fase 5 no se ha iniciado y la comprobación individual sigue reservada al estudiante.

### Práctica — pregunta 2

La matriz `precios` tiene 10.000 filas (escenarios) y 52 columnas (semanas). Si se cambia `precios.sum(axis=1)` por `precios.sum(axis=0)`, ¿qué se estaría sumando?

**Respuesta literal recibida:** «Estaría sumando los precios de los 10.000 escenarios para cada semana, obteniendo 52 valores, en lugar del total de las 52 semanas por escenario. ¿Es correcto?».

**Retroalimentación:** Correcta: axis=0 suma las filas para cada columna, por lo que produce 52 valores, uno por semana. axis=1 suma las 52 semanas dentro de cada escenario y produce 10.000 valores. Solo esta última suma, multiplicada por el consumo semanal, corresponde al costo anual de cada escenario; sumar escenarios alternativos no representa un costo anual realizable de la flota.

**Comprobación aislada posterior al intento:** matriz de precios (10.000, 52); suma axis=0 con forma (52,) y suma axis=1 con forma (10.000,). Primera columna contrastada mediante un bucle. Evidencia: `_revision/comprobacion_practica_fase4_pregunta2.json`. Se comprobaron las huellas de los archivos oficiales y se conservó el código con todas sus salidas. No se repitió la simulación ni se modificó el programa oficial.

### Práctica — pregunta 3

¿Cómo explicarías a la gerencia qué significa que el presupuesto recomendado de US$10.999.100 tenga una cobertura simulada del 90 %?

**Respuesta literal recibida:** «Significa que el presupuesto alcanzaría para cubrir el costo anual en el 90 % de los escenarios simulados y se superaría en el 10 % restante. No es una garantía del gasto real. ¿Es correcto?».

**Retroalimentación:** Correcta: la cobertura del 90 % corresponde a la proporción de escenarios simulados cuyo costo anual no supera el presupuesto. En los 10.000 escenarios guardados, 9.000 quedan cubiertos y 1.000 lo superan. Es un resultado condicionado a los datos y supuestos del modelo, no una garantía del gasto real.

**Comprobación posterior al intento:** conteo de los costos guardados respecto del presupuesto de US$10.999.100: 9.000 cubiertos y 1.000 que lo superan. Coincide con el resumen aprobado. Evidencia: `_revision/comprobacion_practica_fase4_pregunta3.json`. Sin nueva simulación ni cambios a código, salidas o gráficos oficiales.

### Práctica — pregunta 4

¿Qué supuesto de la simulación podría dejar de cumplirse en el futuro y por qué afectaría la recomendación de presupuesto?

**Respuesta literal recibida:** «Podría dejar de cumplirse que los cambios históricos del precio sean representativos del futuro. Un aumento extraordinario del combustible podría hacer que el presupuesto recomendado resulte insuficiente. ¿Es correcto?».

**Retroalimentación:** Correcta: identificas el supuesto de que los cambios históricos del precio sean representativos del futuro. Si los aumentos futuros son mayores o más persistentes de lo que recoge ese historial, la simulación podría subestimar el costo y el riesgo de exceder el presupuesto. La cobertura real podría ser inferior al 90 % simulado; esta posibilidad no cuantifica un nuevo presupuesto ni garantiza que necesariamente vaya a ocurrir.

**Revisión conceptual:** contrastada con el supuesto «Historial representativo» de Fase 2. No se ejecutó un choque, no se cuantificó una nueva cobertura ni se modificó el modelo. Se conservaron las celdas de código con sus salidas y las huellas de fuentes, base, resultados y gráficos oficiales.

### Práctica — pregunta 5

¿Por qué elegiste el gráfico de evolución histórica del combustible y el histograma de costos anuales para defender la recomendación de presupuesto?

**Respuesta literal recibida:** «La evolución histórica muestra cómo cambia el precio del combustible y el histograma muestra la distribución de los costos simulados y el riesgo de superar el presupuesto. Juntos ayudan a justificar la recomendación. ¿Es correcto?».

**Retroalimentación:** Correcta: la línea muestra la evolución del precio promedio semanal y aporta contexto histórico; el histograma muestra la distribución de los costos anuales simulados y permite ubicar los presupuestos y el riesgo de superarlos. Juntos conectan el comportamiento del precio con la decisión de presupuesto. La línea histórica por sí sola no predice los precios futuros.

**Revisión conceptual:** contrastada con la selección y justificación de Fase 3 y el plan aprobado de Fase 4. No se regeneraron gráficos ni se modificaron datos, código o salidas oficiales.

### Práctica — pregunta 6: última de esta ronda

¿Por qué dejaste fuera la relación entre CPI y desempleo y el ranking de desempleo al preparar los gráficos para esta decisión de presupuesto?

**Respuesta literal recibida:** «Los dejé fuera porque aportan contexto económico, pero no responden directamente a la decisión del presupuesto de combustible. Preferí centrar los gráficos en su precio y el riesgo de los costos simulados. ¿Es correcto?».

**Retroalimentación:** Correcta: justificas los descartes por su pertinencia para la decisión de presupuesto. La relación CPI–desempleo y el ranking de desempleo pueden aportar contexto económico o territorial, pero no muestran directamente la distribución del costo de combustible ni la cobertura del presupuesto. La selección conserva el foco en precio, costo y riesgo; no implica que esas variables carezcan de utilidad para otros análisis.

**Revisión conceptual:** contrastada con los descartes documentados en Fase 3 y el plan aprobado de Fase 4. Sin nuevos cálculos o gráficos. Código, salidas y archivos oficiales conservados.

### Estado de la ronda y ensayo pendiente

Se completó la ronda de seis preguntas: seis respuestas propias recibidas y revisadas como correctas. No hay pregunta de práctica activa. El acierto registrado corresponde al chat, no a la evaluación del profesor.

**Solicitud de ensayo:** Realiza un ensayo oral de 60–90 segundos, sin leer y usando un cronómetro. Después comparte lo que dijiste, con tus propias palabras, y la duración real medida para revisar claridad, contenido y tiempo.

Contenido y duración todavía no recibidos. No se infiere la duración por el tiempo entre mensajes. Fase 4 sigue abierta y pendiente de ensayo, revisión y cierre; sustentación real y evaluación del profesor sin reportar. Fase 5 sin iniciar.

### Cierre de Fase 4 solicitado por el estudiante

El 6 de diciembre de 2026 indicó: «Cerremos la fase 4». Se registra el cierre de preparación en el chat: materiales listos y seis respuestas de práctica revisadas como correctas. No se recibió el contenido ni la duración de un ensayo cronometrado. La sustentación real y la evaluación del profesor siguen sin confirmar; no se acreditan desde este cierre.

## Fase 5 — Planificación pendiente de aprobación

Se revisó la Fase 5 de la guía y su relación con la rúbrica. El plan propone recoger primero la valoración propia del estudiante, contrastarla con verificaciones y decisiones personales realmente comunicadas, redactar una reflexión fiel para revisión y actualizar el inventario de pendientes. No se ha recogido esa respuesta ni redactado la metacognición. La comprobación individual sigue reservada al estudiante.

Se creó `plan_fase_5.md` y se incluyó su resumen en el notebook. Las 45 celdas de código y sus salidas se conservaron idénticas; no se ejecutó el notebook ni se modificaron datos, base, simulación o gráficos. Fase 5 pendiente de aprobación expresa.

### Aprobación de Fase 5 e inicio de la reflexión

El 6 de diciembre de 2026 el estudiante indicó: «Apruebo el plan de la Fase 5. Comencemos con la pregunta de reflexión sobre mi experiencia y mantén actualizado el registro.».

**Pregunta planteada:** Desde tu experiencia, ¿qué fue más difícil —supervisar el modelo y la simulación o conseguir gráficos minimalistas— y qué verificaste o pediste corregir personalmente?

Respuesta personal pendiente. Se actualizó el notebook con el estado de aprobación y esta pregunta, sin redactar la metacognición del informe. Código y salidas anteriores, fuentes, base y gráficos conservados. La siguiente acción depende de la respuesta personal para no inventar experiencias o correcciones.

### Respuesta personal recibida y desarrollo de la reflexión

**Respuesta literal del estudiante:** «Me resultó más difícil supervisar el modelo y la simulación, dada la generación de código por parte de la IA, en ocasiones fue necesario revisar con detenimiento el funcionamiento del código para entender bien que salida se generaba y porque se generaba, esto con el fin de entender y verificar los resultados. Revisé fechas, nulos, conteos y resultados; no necesité pedir correcciones específicas, aparte de las netamente estéticas y de desarrollo del informe».

La valoración expresa mayor dificultad al supervisar el código del modelo y la simulación, por la necesidad de entender las salidas y sus causas. Confirma revisión de fechas, nulos, conteos y resultados. Declara que no pidió correcciones específicas, salvo ajustes estéticos y de desarrollo del informe, sin identificar cambios particulares. No se le atribuye el ajuste de contraste del histograma u otro control realizado por el asistente.

Se incorporó una reflexión basada en esta respuesta en 5.1; se contrastó con las verificaciones previamente comunicadas en 5.2 y se preparó un inventario de pendientes reales en 5.3. Redacción asistida por Codex, pendiente de revisión personal y cierre de Fase 5. No se añadieron aprendizajes o mejoras futuras no comunicados.

El inventario distingue archivos locales presentes de elementos no incorporados o no confirmados: respuestas individuales, captura de aprobación, enlace compartido y acceso, sustentación y entrega. Sin publicar, subir o cambiar permisos. Las 45 celdas de código y sus salidas se conservaron idénticas y los archivos oficiales mantuvieron sus huellas; no se repitió la simulación ni se regeneraron gráficos. Notebook: 115 celdas.

### Validación personal y cierre de Fase 5

El estudiante confirmó el 6 de diciembre de 2026: «Sí, la redacción refleja mi experiencia. Demos por cerrada la Fase 5, actualiza el registro y muéstrame qué queda pendiente para completar la entrega.». Se registra la revisión favorable de la reflexión y el cierre expreso de Fase 5, sin modificar su redacción. Fases 0–5 cerradas en el chat.

Se actualizaron el inventario de 5.3, README y plan de Fase 5, y se creó `pendientes_entrega.md`. Se separan archivos locales listos de las acciones pendientes: comprensión individual, captura de aprobación, revisión de la síntesis de bitácora, carpeta compartida y prueba de enlaces, revisión de la versión final, sustentación real y carga en Moodle. No se acredita publicación, permisos, ensayo, sustentación o entrega no confirmados.

Las 45 celdas de código y sus salidas se conservaron idénticas, al igual que las huellas de fuentes, base, salidas y gráficos. La reflexión validada no se cambió y no se repitió el código.

## Consolidación de la bitácora resumida para la entrega

Por solicitud del estudiante, se consolidó una sección del notebook con solicitudes y resultados por fase, verificaciones personales, fechas y nulos, conteos de la base, semilla y métricas, decisiones y correcciones atribuidas a quien las realizó. Se añadió una guía de evidencia visual: plan previo de Fase 2 y aprobación expresa inmediatamente posterior, documentados en intercambios 8–9. Se recomienda una captura si cabe todo legible, o dos consecutivas si no cabe. No se tomó ni fabricó una captura; su incorporación sigue pendiente.

La sección de comprensión individual se colocó después de la síntesis y la guía, sin redactar respuestas. Fases 0–5 permanecen cerradas y la reflexión validada se conserva. Notebook: 117 celdas, 45 de código con sus salidas idénticas y dos gráficos embebidos. Se conservaron las huellas de fuentes, base, resultados y gráficos. Se actualizaron README y pendientes de entrega para marcar la consolidación como completada y la captura como pendiente.

## Capturas aportadas por el estudiante e incorporadas al informe

El estudiante aportó tres imágenes reales del chat y autorizó agregarlas. Se inspeccionó su contenido: solicitud y comienzo del plan de Fase 2; parámetros, semilla y resultados previstos; controles, petición de aprobación y autorización expresa. Se copiaron sin cambios a `evidencias/` y se embebieron como tres adjuntos PNG de una celda Markdown junto a la bitácora resumida. Sus bytes se contrastaron con los originales y se registraron dimensiones y huellas en `evidencias/manifest_capturas.json`. Evidencia visual completada, sin recortes, retoques o imágenes recreadas.

Se acordó dejar la exportación real del chat como último paso de preparación para agregarla como archivo complementario y referenciarla en el notebook. Está pendiente; no se generó un supuesto chat completo a partir del registro resumido. La consulta de herramientas disponibles no expuso una herramienta específica de exportación de chat; su obtención se resolverá al realizar ese paso.

Se actualizaron inventario, README y pendientes. Fases 0–5 siguen cerradas. No se modificó la reflexión validada, las 45 celdas de código ni sus salidas; fuentes, base, resultados y gráficos conservaron sus huellas. Notebook: 117 celdas, dos gráficos de resultados y tres capturas embebidas. Sin publicar, subir o cambiar permisos.

## Preparación de la carpeta de Drive e integración del Taller 5 en GitHub

El estudiante autorizó organizar la carpeta final para Drive y publicar todo el material del taller en su repositorio de la materia, actualizar el README y añadir el enlace al notebook. La exportación del chat permanece reservada para el último paso. Se obtuvo una copia actual del repositorio; contenía Taller 6. Se prepara `Taller-5/` de forma independiente y se conservan los requisitos y archivos de Taller 6.

La selección incorpora notebook, CSV, SQLite, apoyo original, instrucciones, diapositivas de Módulo 5, salidas, gráficos, evidencias, planes, bitácora, registro, requisitos y fuentes auxiliares con sus resultados. Se excluyen bibliotecas, entornos, cachés, archivos temporales e historial Git. Se prepara `entrega/Taller_5/` y ZIP con manifiesto SHA-256; cada archivo de las copias y del ZIP se contrastó con la fuente.

Se ejecutó una copia aislada de la estructura: 45 celdas de código, sin errores, métricas y arrays idénticos, gráficos idénticos, tres capturas preservadas. Fue una ejecución secuencial Python con bibliotecas del entorno, no una interfaz Jupyter. Los archivos de trabajo originales no se ejecutaron ni modificaron durante esa comprobación. La publicación remota se verificará después de preparar el cambio.

### Publicación de GitHub verificada

Se publicó el material en `main` mediante Git, con el primer commit a2a97c2e956950bd94fba0921aa7e80d7902746a. La API pública de GitHub confirmó que el repositorio es público y que los identificadores de contenido de todos los archivos del Taller 5 y el README principal coinciden con la revisión publicada. Los árboles de Taller 6 y .streamlit, y los requisitos de raíz, permanecieron idénticos al estado previo. La verificación corrigió la lectura UTF-8 de nombres con tildes, sin cambiar esos archivos. La actualización documental posterior registra este estado y se sincroniza con Drive, ZIP y GitHub.

La subida a Drive, su enlace, las respuestas individuales, la exportación íntegra del chat y la entrega en Moodle siguen pendientes. No se exportó el chat en este paso.

## Enlace de Drive y validación del ámbito organizacional

El estudiante informó la subida y aportó https://drive.google.com/drive/folders/1rslViVXFeobgo2o7LFGjIR3rsXADOlUe?usp=sharing. Inicialmente describió el acceso como disponible para cualquiera con el vínculo. La consulta externa sin cookies redirigió al inicio de sesión y el navegador mostró que la organización propietaria restringía el acceso. No se cambiaron permisos ni se intentó eludir esa restricción.

Después aclaró: «El acceso es para las personas de la organizacion, por lo que ya internamente lo valide, asumelo como funcional». Se adopta su validación interna y se registra el enlace como funcional para personas de la organización, distinguiéndolo de un enlace público externo. La subida y validación pertenecen al estudiante, no a una comprobación de contenido realizada por el asistente.

Se incorporó el enlace al notebook y README del taller y del repositorio, se actualizaron pendientes y se regeneraron las copias locales y el ZIP. Los cambios no se suben automáticamente a Drive. La exportación del chat sigue reservada para el último paso. Código, salidas, datos y reflexión validados se conservaron.

## Exportación de mensajes del chat e incorporación del anexo

Se identificó este chat mediante las herramientas de Codex y se leyeron las cuatro páginas de turnos históricos, agotando los cursores y sin páginas de elementos pendientes. Se actualizó el turno en curso antes de fijar el corte en 2026-12-06 22:35:00 UTC. Se exportaron 124 mensajes originales (30 del estudiante, 94 de Codex) en 29 turnos, con sus estados y tiempos de aplicación. Ningún mensaje supera el límite de 20.000 caracteres de la lectura: máximo observado 8.783.

La transcripción Markdown y el JSON conservan preguntas, aprobaciones, comentarios y respuestas; no se reconstruyeron a partir de la bitácora resumida. Se excluyeron herramientas, comandos y elementos de razonamiento, y se enlazaron las tres capturas originales. El último turno estaba en curso; las actualizaciones y la respuesta final posteriores al corte no están incluidas. La configuración del chat observada fue gpt-6.1-sol, esfuerzo high; no se atribuye a cada mensaje histórico porque la fuente no expone ese dato por turno.

Se añadió el anexo al notebook y se actualizaron README, pendientes y carpeta organizada; se regeneran manifiestos y ZIP y se sincroniza el repositorio. La revisión no modifica datos, SQLite, gráficos, código, salidas o reflexión validada. Se documentan los archivos a reemplazar en Drive; no se actualiza Drive automáticamente.

## Revisión final después del reemplazo en Drive

El estudiante confirmó que reemplazó el ZIP y el notebook, y solicitó revisar la entrega excluyendo la sección de respuestas individuales por disponibilidad de tiempo. Se registra esa omisión como decisión del estudiante, sin marcar respuestas como completas o atribuir una exención al profesor.

Se verificaron los 93 archivos contra el manifiesto, ZIP y copia de GitHub, la integridad de SQLite y sus conteos, las 45 celdas con salidas guardadas y sin errores, los 103 controles guardados de Fases 0–3, la coherencia de costos y P90, los dos gráficos, las tres capturas y la exportación de 124 mensajes. La revisión no repitió la ejecución completa ni acreditó una interfaz Jupyter. Los archivos ya subidos permanecieron intactos.

Se preparó `entrega/Vivas_Dallos_Leonard_David_A5.ipynb` como copia separada para Moodle: código, salidas, reflexión y adjuntos conservados; 34 enlaces relativos de Markdown convertidos a URLs completas de GitHub para que los anexos abran al descargar el archivo por separado. La sección individual está marcada como omitida según la instrucción recibida. La evidencia de revisión y las huellas están en `entrega/revision_final_entrega.json`.

La copia original del proyecto y el ZIP no se regeneraron, evitando otro reemplazo en Drive por esta revisión. La actualización de bitácora y registro queda en la carpeta de trabajo. Dentro del alcance técnico solicitado, falta subir la copia para Moodle y confirmar el envío. La sustentación real es externa al archivo y no se acredita como realizada.

## Cierre del Taller 5 — envío confirmado por el estudiante

El 6 de diciembre de 2026 el estudiante indicó: «Ya subí el notebook a Moodle y confirmé el envío. Actualiza el registro y demos por cerrado el Taller 5.». Se registra el envío y su confirmación en Moodle según su declaración, y se cierra el Taller 5 por solicitud expresa. No se inspeccionó el comprobante ni se atribuye al asistente la entrega en la plataforma.

Se conservaron sin cambios el notebook para Moodle, el notebook del proyecto y el ZIP, verificados por sus huellas contra la revisión final. Este cierre solo actualiza los registros de trabajo y el archivo de cierre; no cambia los archivos entregados, las respuestas individuales omitidas o el corte de la exportación del chat. Sin tareas activas del taller; no se atribuye una evaluación o sustentación real no reportada.

## Sincronización de los registros de cierre en GitHub

El estudiante solicitó: «Sincroniza también el registro y la bitácora de cierre en GitHub, sin modificar el notebook ni el ZIP que ya entregué.». Se sincronizan exclusivamente `registro_chat.md` y `bitacora.md` en `Taller-5/`, incluyendo la revisión final y su confirmación del envío de Moodle y cierre. El notebook de trabajo, las copias del proyecto y de Moodle, el notebook del repositorio y el ZIP entregado se protegen mediante contraste de sus huellas. No se ejecuta el generador de entrega ni se modifica el manifiesto o el corte de la transcripción.

El manifiesto permanece como evidencia de la instantánea entregada; los dos registros de cierre son documentación posterior a esa instantánea. Esta sincronización no requiere sustituir de nuevo archivos en Drive o Moodle. Taller 5 cerrado.
