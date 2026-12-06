# Plan de Fase 0 — Ingesta y calidad

**Estado: Fase 0 cerrada expresamente por el estudiante el 6 de diciembre de 2026. Plan aprobado el 3 de diciembre; ejecución, verificaciones y política de conservar nulos confirmadas.** Se conserva aquí la planificación previa; las evidencias se encuentran en el notebook y la bitácora.

**Decisión de cierre:** se conservan todos los nulos y registros. MarkDown1–5 permanecen tal como están. Solo se deja abierta para el futuro la evaluación de estimaciones de CPI y Unemployment; no se aplican ni autorizan ahora.

**Aprobación registrada:** «Apruebo el plan de la Fase 0. Procede a crear y ejecutar esa sección del notebook, mantén actualizado el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 1».

**Ampliación del estudiante al aprobar:** incluir Colab mediante Drive, siguiendo la referencia del Taller 4, y lectura local. La ejecución del proyecto usa la alternativa local; la de Colab queda preparada sin autenticar una cuenta.

## Objetivo

Comprobar que el archivo original puede leerse correctamente, que sus fechas y su unidad de observación son consistentes y que se conocen los datos faltantes antes de modelar o simular. Dejar evidencias reproducibles y explicaciones comprensibles en el informe.

## Entregables previstos

1. `Taller_5.ipynb`: notebook acumulativo del taller, inicialmente con portada, acuerdos, contexto y Fase 0. Celdas de explicación, código, resultados y análisis en español.
2. `bitacora.md`: registro de la solicitud, plan aprobado, controles ejecutados, resultados, decisiones y correcciones. No se atribuirán al estudiante comprobaciones que no haya realizado.
3. `salidas/fase_0/`: tablas de calidad y un resumen de controles para contrastar con las salidas del notebook.
4. `README.md`: instrucciones iniciales para reproducir la Fase 0 y dependencias utilizadas; se ampliará en las fases siguientes.
5. Actualización de `registro_chat.md` con aprobación, modelo, tiempo medido, preguntas y cierre de la fase.

## Secuencia de ejecución propuesta

### 1. Preparar el notebook reproducible

- Trabajar únicamente dentro de `Taller 5`.
- Leer `U4_sales_forecasting_train.csv` mediante una ruta relativa a la carpeta del notebook.
- Conservar el CSV y `Unidad_5.ipynb` originales sin modificaciones.
- Identificar las versiones de las dependencias empleadas y documentar cómo ejecutar el notebook de principio a fin.
- Incluir una breve descripción del problema, de la unidad de observación y de las variables. No presentar aún resultados de otras fases.

### 2. Validar estructura y lectura

- Comprobar presencia de las 12 columnas esperadas, cantidad de filas y cantidad de tiendas y semanas.
- Revisar tipos numéricos y valores de `IsHoliday`; detectar conversiones fallidas en lugar de ocultarlas.
- Revisar duplicados de la combinación tienda-fecha y consistencia del festivo para una misma fecha.
- Contrastar con las referencias de la actividad: 45 tiendas, 182 semanas y 8.190 registros. Si existe una diferencia, mostrarla y detener el avance cuando afecte la interpretación.

### 3. Verificar fechas

- Interpretar `Date` con formato explícito `%d/%m/%Y`; un valor inválido debe quedar identificado.
- Mostrar ejemplos de fecha original y fecha interpretada, incluyendo `05/02/2010`.
- Mostrar fecha mínima, máxima y distribución de los días de la semana.
- Comprobar que las fechas son viernes y que el periodo coincide con 2010-02-05 a 2013-07-26.
- Aclarar que mayo es un mes válido del histórico: los controles son el formato, el rango y el día de la semana.

### 4. Diagnosticar datos faltantes

- Reconocer marcadores de ausencia, como `NA`, y distinguirlos de ceros reales.
- Construir una tabla por columna con número y porcentaje de faltantes.
- Describir su distribución temporal por mes y año, especialmente en `CPI`, `Unemployment` y `MarkDown1` a `MarkDown5`.
- Mostrar periodos afectados y comprobar si la ausencia cambia entre tiendas.
- Evitar crear gráficos en esta fase; los dos gráficos de decisión pertenecen a la Fase 3.

### 5. Formular y documentar el tratamiento

- Propuesta inicial: conservar todas las filas y mantener los faltantes como valores ausentes, sin imputación automática, porque la Fase 1 debe conservar el número original de registros.
- Explicar por qué «sin dato» no equivale a cero, especialmente en las promociones.
- Verificar el estado de `Fuel_Price`, que será necesario para la simulación posterior.
- Si el diagnóstico exige un tratamiento adicional o cambia este plan, presentar la decisión concreta al estudiante antes de aplicarla.

### 6. Guardar y revisar las evidencias

- Guardar tablas de faltantes, su resumen temporal y un resumen de controles dentro de `salidas/fase_0/`.
- Ejecutar el notebook desde un entorno limpio para comprobar que funciona de principio a fin.
- Revisar que las explicaciones correspondan a los resultados ejecutados y que no existan resultados guardados ajenos a este CSV.
- Presentar al estudiante las salidas y señalar qué debe comprobar personalmente: interpretación de una fecha, conteos y una columna con faltantes.
- Registrar por separado las comprobaciones del asistente y las confirmadas por el estudiante.

## Relación con la rúbrica

- **Arquitectura:** establecer la unidad tienda-semana y los conteos de referencia antes de construir la estrella.
- **Supervisión y reproducibilidad:** conservar plan, aprobación, código ejecutable y evidencias, con instrucciones de ejecución.
- **Comprensión:** explicar las decisiones de lectura y calidad para que puedan defenderse oralmente.

## Límites de esta aprobación

La aprobación autoriza crear y ejecutar la Fase 0 con las salidas indicadas. No autoriza aún construir la base estrella, ejecutar Monte Carlo, elegir o elaborar los gráficos finales ni redactar conclusiones de fases posteriores. La sección de comprobación individual se reservará para el estudiante conforme a la guía.

## Criterio de cierre

La fase estará lista para revisión cuando existan resultados reproducibles sobre estructura, fechas, duplicados y faltantes; una política de tratamiento explícita; y una bitácora que identifique qué se verificó y quién lo verificó. Después de presentar las evidencias se preparará, por separado, el plan de Fase 1.
