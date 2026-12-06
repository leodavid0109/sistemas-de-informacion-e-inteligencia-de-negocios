# Plan de Fase 4 — Preparación del pitch y defensa del código

**Estado: preparación cerrada por solicitud expresa del estudiante el 6 de diciembre de 2026 («Cerremos la fase 4»). Materiales preparados y seis respuestas de práctica correctas. Ensayo cronometrado no reportado; sustentación real y evaluación del profesor sin confirmar.**

**Aprobación recibida:** «Apruebo el plan de la Fase 4. Prepara el resumen del pitch y la guía de defensa del código en el notebook, actualiza el registro y comencemos la práctica con una pregunta a la vez».

Se conserva la planificación previa. La preparación realizada y el estado de práctica están en las secciones 4.1–4.7 del notebook, la bitácora y el registro. El cierre de preparación se registra sin acreditar una presentación real o un ensayo que no se reportó.

## Objetivo y antecedentes

Preparar una sustentación clara de 60–90 segundos, sin leer un guion, que defienda la recomendación de presupuesto, la elección y el descarte de gráficos y un supuesto del modelo. Preparar también la pregunta sorpresa de código que el estudiante deberá responder o modificar a mano sin IA durante la sustentación.

Corresponde al criterio «Criterio y Pitch (Sustentación Oral)», con peso del 20 %. Según la guía, la presentación real será en un subgrupo de 4–5 estudiantes; la califica el profesor. La preparación y práctica de este chat no sustituyen esa presentación o su evaluación.

El estudiante cerró la Fase 3 el 6 de diciembre de 2026, después de comunicar que verificó los dos gráficos y su legibilidad. Se conserva esa declaración, sin atribuir una revisión específica de cada control numérico o una prueba física en iPad.

## Paso 1. Consolidar una ficha de respaldo con las cifras existentes

Consultar el resumen aprobado de Fase 2 y los gráficos de Fase 3, sin recalcular la simulación o modificar el modelo. Preparar una tabla breve en el notebook con:

- Presupuesto recomendado: US$10.999.100,00; P90 redondeado hacia arriba al dólar entero.
- Cobertura simulada: 90 %; sobrecosto del recomendado: 10 %.
- Presupuesto ingenuo: US$9.709.555,56; probabilidad de superarlo: 79,41 %.
- Base del ejercicio: 10.000 escenarios de 52 semanas, consumo semanal de 50.000 galones para toda la flota y semilla 20261206.
- Origen: 182 precios promedio semanales de 45 tiendas y 181 cambios históricos.

La ficha distingue los importes exactos de expresiones orales abreviadas como «cerca de once millones de dólares». No presentará una cobertura condicionada al modelo como garantía del gasto real ni confundirá el precio inicial con una semana adicional de consumo.

## Paso 2. Organizar el pitch en tres bloques

**Meta de preparación: unos 80 segundos**, dejando margen dentro de 60–90. La distribución es orientativa; no equivale a un ensayo cronometrado ya realizado.

| Tiempo propuesto | Qué debe comunicar | Evidencia de apoyo |
|---|---|---|
| 0–25 s | Recomendación de presupuesto y riesgo que cubre; contraste esencial con el ingenuo | P90, importe recomendado y probabilidades de Fase 2 |
| 25–55 s | Por qué la línea responde tendencia y el histograma responde distribución; por qué se dejaron fuera las otras preguntas | Los dos gráficos y la selección de 3.1 |
| 55–80 s | Un supuesto que podría fallar y cómo limita la decisión; cierre claro de la recomendación | Supuestos de 2.9 y cobertura condicionada |

Se preparará un esquema corto de ideas y un resumen escrito del pitch en el notebook, como exige el informe. No se redactará un texto para leer durante la presentación ni se asumirá que memorizar una respuesta demuestra comprensión.

## Paso 3. Preparar los argumentos de diseño y negocio

El material de apoyo deberá permitir al estudiante explicar con sus palabras:

1. **Línea:** muestra la evolución de los precios promedios; el último punto se destaca por ser P0, no porque sea una cotización actual o una predicción.
2. **Histograma:** muestra cómo se distribuyen los costos y dónde caen ambos presupuestos; se diferencia de comparar categorías con barras.
3. **Descartes:** relación CPI–desempleo para exploración macroeconómica y ranking de desempleo para priorización territorial; la pantalla se dedicó a costo y riesgo de combustible.
4. **Minimalismo e integridad:** datos completos, frecuencias desde cero, etiquetas directas, color con propósito, sin cuadrícula o elementos que exageren diferencias.
5. **Límite del modelo:** seleccionar un supuesto pertinente y conectar su posible incumplimiento con la interpretación del presupuesto.

Se evitará convertir el pitch en una descripción exhaustiva del notebook o enumerar todos los percentiles sin explicar la decisión.

## Paso 4. Ubicar y comprender fragmentos reales de código

Preparar una guía de navegación a las celdas existentes. No inventar un programa distinto para la defensa. Áreas propuestas:

- Consulta SQL del precio promedio semanal y comprobación de 45 tiendas.
- Generación de índices de remuestreo y selección de cambios.
- Acumulación multiplicativa con `cumprod`.
- Suma de 52 precios por escenario y multiplicación por consumo semanal.
- Cálculo de percentiles y proporción de escenarios que supera un presupuesto.
- Correspondencia de claves de tienda y calendario, si se pregunta por el modelo estrella.

La guía explicará qué entra, qué sale y qué representa la operación, no solo el nombre de una función. El estudiante debe poder localizar y explicar una línea concreta.

## Paso 5. Practicar preguntas sin anticipar las respuestas personales

Proponer preguntas de ensayo basadas en ese código y cambios controlados de un parámetro o condición. Se pedirán de una en una, dejando al estudiante formular primero su explicación o predicción sin apoyarse en una respuesta de IA.

Secuencia de práctica propuesta:

1. Señalar un fragmento real y pedir qué representa y qué unidades maneja.
2. Plantear un cambio pequeño, por ejemplo de consumo semanal o de una condición de comparación, y pedir predecir su efecto antes de ejecutar.
3. Revisar la respuesta aportada por el estudiante y dar retroalimentación concreta.
4. Si se necesita comprobar la predicción, usar una prueba aislada en memoria o una copia de práctica. No sobrescribir la simulación, los presupuestos o los PNG de entrega.

No se inventarán respuestas, aciertos, correcciones o ensayos del estudiante. Las cinco preguntas de comprobación individual que la guía exige responder sin IA permanecerán reservadas para su trabajo; esta preparación no las completará ni las tratará como respuestas ya dadas.

## Paso 6. Ensayar y revisar el tiempo real

El estudiante hará un ensayo con cronómetro y sin leer. Si comunica su duración y contenido, se registrarán como información reportada por él, junto con ajustes de claridad o extensión. Si no se realiza el ensayo en el chat, se dejará explícitamente pendiente.

Criterios de revisión del ensayo:

- Dura entre 60 y 90 segundos y abre con la decisión.
- Usa cifras coherentes con el proyecto y explica el nivel de riesgo.
- Justifica los dos tipos de gráfico y ambos descartes.
- Explica al menos una limitación del modelo sin presentar el resultado como certeza.
- Demuestra comprensión de una línea y de un cambio sencillo antes de comprobarlo.
- Se expresa con sus propias palabras y no se limita a leer o describir la pantalla.

El plan de tiempos de la tabla no se registrará como duración observada. No se atribuirá calificación de profesor a la práctica ni se presentará este ensayo como sustentación real.

## Paso 7. Documentar y presentar la preparación para revisión

Ampliar el notebook con una sección de Fase 4 que incluya ficha de respaldo, esquema de intervención, resumen breve del pitch, mapa de código y preguntas de práctica. Mantener estados separados:

| Estado | Cómo se acredita |
|---|---|
| Preparación de materiales | Documentos efectivamente elaborados y presentados |
| Práctica personal | Respuestas y duración que aporte el estudiante |
| Sustentación real en clase | Confirmación posterior del estudiante; no se presume desde el chat |

Actualizar README, bitácora y registro con modelo identificable, tiempo trabajado, preguntas planteadas, respuestas realmente recibidas y ajustes. Las evidencias numéricas y los gráficos de las fases cerradas permanecen intactos.

## Entregables previstos después de aprobar

1. `Taller_5.ipynb`, ampliado con el resumen del pitch y los materiales de apoyo descritos.
2. Preguntas de práctica y registro de las respuestas que efectivamente dé el estudiante; ensayo personal y presentación real con su estado explícito.
3. README, bitácora y registro del chat actualizados.

El notebook será la fuente principal de apoyo; no se requiere crear otra presentación ni instalar dependencias. Los materiales se mostrarán para revisión. El cierre de la preparación no se confundirá con haber sustentado ante el profesor.

## Alcance y aprobación

La aprobación recibida autoriza preparar los materiales y comenzar la práctica guiada. No modifica las fases cerradas, no resuelve la comprobación individual ni da inicio a la metacognición de Fase 5. La sustentación real y la evaluación del profesor no se presumen realizadas desde el chat.

**Pregunta de aprobación:** ¿Apruebas este plan de la Fase 4 para preparar el resumen del pitch, la guía de defensa del código y una práctica en la que respondas primero con tus palabras?
