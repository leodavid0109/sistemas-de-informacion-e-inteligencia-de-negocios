# Plan de Fase 1 — Construcción del modelo estrella

**Estado: Fase 1 cerrada expresamente por el estudiante el 6 de diciembre de 2026, después de verificar tablas y conteos de bi.db en VS Code. Fase 2 planificada, pendiente de aprobación y sin ejecución.**

**Cierre comunicado:** «Ya verifiqué las tablas y los conteos de bi.db en VS Code. Demos por cerrada la Fase 1». Se registra esa verificación, sin atribuir otras comprobaciones específicas no mencionadas.

**Aprobación recibida:** «Apruebo el plan de la Fase 1. Procede a construir la base SQLite y ampliar el notebook, mantén actualizado el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 2».

La planificación previa se conserva a continuación. Las evidencias reales están en `Taller_5.ipynb`, `bi.db`, `salidas/fase_1/` y `bitacora.md`.

## Objetivo y relación con la rúbrica

Construir un modelo estrella real, reproducible y verificable, con una observación por tienda y semana. Explicar las claves, la conservación de historia y la agregación de las medidas. Esta fase corresponde al criterio «Modelo estrella y claves (Arquitectura)», con peso del 23 %, y aporta evidencia al criterio de supervisión y reproducibilidad.

La Fase 0 fue cerrada expresamente por el estudiante el 6 de diciembre de 2026, después de confirmar fechas, conteos y faltantes y ratificar su tratamiento.

## Decisiones de entrada ya aprobadas

- Mantener las 8.190 filas del CSV y conservar todos los nulos.
- Mantener MarkDown1–5 tal como están: conservar valores conocidos, ceros explícitos, signos y ausencias, sin imputación.
- Conservar CPI y Unemployment sin estimar en esta fase. El estudiante dejó abierta la posibilidad de evaluar estimaciones futuras según sus cambios; esto no autoriza aplicarlas ahora. Si se aprueban después, se mantendrán separadas de los valores originales y se identificarán como estimaciones.
- Continuar en `Taller_5.ipynb`, conservando la lectura local seleccionada y la alternativa Colab/Drive.

## Herramienta propuesta

Usar **SQLite**, permitido por la guía, mediante la biblioteca estándar `sqlite3` de Python. El archivo del proyecto será `bi.db`, junto al notebook y al CSV. No requiere una dependencia adicional de base de datos y puede utilizarse tanto en local como en Colab. Al preparar el plan solo se comprobó su disponibilidad; después de la aprobación se construyó y verificó la base mediante ejecución local. La autenticación de Colab no se probó.

## Paso 1. Definir el grano y documentar el esquema

El grano de `Fact_Macro_Tienda` será **una fila por tienda y semana**. Se conservará el viernes como fecha representativa de la semana. No se convertirán los datos a observaciones diarias ni se crearán semanas ficticias.

El notebook explicará el papel de cada tabla y sus relaciones antes de presentar el código de construcción.

| Tabla | Contenido | Filas esperadas inicialmente |
|---|---|---:|
| `Dim_Calendario` | Las fechas observadas con sus atributos temporales y festivo | 182 |
| `Dim_Tienda` | Una versión inicial por tienda, preparada para versiones históricas | 45 |
| `Fact_Macro_Tienda` | Claves de contexto y las nueve medidas originales | 8.190 |

## Paso 2. Construir Dim_Calendario

Campos:

- `fecha_key`: entero `AAAAMMDD`, clave primaria; por ejemplo, `20100205`.
- `fecha`: fecha almacenada en formato ISO `AAAA-MM-DD`, única y no nula.
- `semana`: número de semana ISO, con la convención explicada.
- `mes`, `trimestre`, `anio`: atributos calculados desde la fecha; `anio` corresponde al año calendario.
- `es_festivo`: indicador 0/1, validado y no nulo.

Se utilizarán los **182 viernes presentes en la fuente**. El calendario de este proyecto no contendrá días intermedios inventados ni asignará festivos a fechas que la fuente no informa. La consistencia de `IsHoliday` se volverá a verificar antes de cargarlo.

## Paso 3. Construir Dim_Tienda y preparar la historia

Campos:

- `tienda_sk`: entero interno generado por la base; clave primaria, sin significado comercial y sin copiar directamente `Store` como clave del hecho.
- `store_id`: código original de tienda.
- `fecha_inicio`: inicio de vigencia de esa versión dentro del histórico disponible.
- `fecha_fin`: fin exclusivo de vigencia; nulo para una versión abierta.
- `es_actual`: indicador 0/1 de versión actual.

Inicialmente existirán **45 filas**, una versión por tienda. `fecha_inicio` indicará el comienzo de cobertura del archivo para esa tienda; **no se interpretará como su fecha real de apertura**. Las versiones iniciales tendrán `fecha_fin` nulo y `es_actual = 1`.

Se documentará SCD tipo 2: un futuro cambio de atributo generaría otra fila con otra `tienda_sk` y el mismo `store_id`, cerrando la vigencia anterior. La fecha del hecho determina qué versión le corresponde. Se comprobarán intervalos válidos, ausencia de solapamientos y una sola versión actual por tienda.

El CSV no contiene región, formato ni eventos históricos de cambio. No se añadirán esos atributos como si fueran reales ni se fabricará una fila número 46. El caso «Madrid» se explicará con un ejemplo didáctico identificado como ficticio, separado de los datos y sin alterar `bi.db`.

## Paso 4. Construir Fact_Macro_Tienda y aplicar integridad

Campos:

- `tienda_sk` y `fecha_key`: claves externas obligatorias hacia las dimensiones.
- `Temperature`, `Fuel_Price`, `CPI`, `Unemployment` y `MarkDown1`–`MarkDown5`: las nueve medidas, con tipos numéricos y sus nulos conservados como `NULL`.

La combinación `tienda_sk`–`fecha_key` identificará una observación de manera única. La asignación de tienda considerará su intervalo de vigencia, de modo que el diseño sea compatible con SCD tipo 2.

Se habilitará explícitamente la comprobación de claves externas en SQLite. La carga se hará de forma controlada y repetible: ejecutar el notebook desde cero deberá producir el mismo modelo sin duplicar filas. Una ejecución fallida no debe dejar una base presentada como válida. Solo se manipularán archivos y tablas del proyecto, preservando la fuente original.

## Paso 5. Mostrar consultas SQL de comprobación

Se mostrarán las consultas y sus resultados en el notebook, además de guardarlos en `salidas/fase_1/`.

| Comprobación | Resultado esperado |
|---|---:|
| Filas de Dim_Calendario | 182 |
| Filas iniciales de Dim_Tienda | 45 |
| Filas de Fact_Macro_Tienda | 8.190 |
| Diferencia entre conteo de hechos y CSV original | 0 |
| Hechos sin tienda | 0 |
| Hechos sin calendario | 0 |
| Duplicados del grano | 0 |
| Hechos fuera de vigencia de su versión de tienda | 0 |
| Tiendas sin una única versión actual | 0 |
| Intervalos de vigencia inválidos o solapados | 0 |
| Incumplimientos de integridad referencial | 0 |
| Diferencias en valores y patrones de nulos frente al CSV preparado | 0 |

Las últimas comparaciones se harán reconstruyendo el contexto tienda-fecha mediante las dimensiones: `tienda_sk` no se confundirá con el código original. Se contrastarán cantidades de nulos por medida y valores conocidos con la precisión de origen, sin redondear para cargar. La interpretación numérica del archivo se comprobará con tolerancia apropiada a su representación decimal.

## Paso 6. Justificar claves y aditividad

El notebook desarrollará la explicación y cerrará con **máximo dos párrafos de decisión de arquitectura**, como pide la guía:

1. Diferencia entre la clave estable de calendario `AAAAMMDD` y la clave generada de la versión de tienda; relación con el caso «Madrid» y la conservación de historia en SCD tipo 2.
2. Clasificación de las medidas y criterio de agregación mensual.

Propuesta de agregación que deberá quedar explicada y comprobada:

| Medida | Clasificación propuesta | Resumen mensual del proyecto |
|---|---|---|
| Temperature | No aditiva | Promedio de valores semanales conocidos, informando cobertura |
| Fuel_Price | No aditiva | Promedio de precios semanales; no sumar precios unitarios |
| CPI | No aditiva | Promedio del nivel del índice disponible, etiquetado como tal; no confundirlo con inflación |
| Unemployment | No aditiva | Promedio de las tasas semanales conocidas, sin atribuirlo a una tasa poblacional ponderada |
| Cada MarkDown | Aditiva según el tratamiento de la actividad como magnitud promocional de flujo | Sumar cada categoría por separado, conservando signos e informando cobertura |

Los promedios describirán las semanas disponibles; no serán estimaciones del resto del periodo. La interpretación aditiva de MarkDown seguirá el ejercicio, sin inventar su unidad monetaria ni justificar sumar entre sí categorías cuyo significado no se conoce. Si un mes está completamente ausente, su resultado seguirá siendo nulo; si está parcialmente observado, se señalará como parcial. Se informarán observaciones válidas y esperadas. No se forzará una clasificación semiaditiva si ninguna medida del archivo corresponde a ella.

## Paso 7. Reproducir, documentar y presentar la revisión

- Ejecutar el notebook desde un proceso limpio hasta el final de la Fase 1, revisando también que la Fase 0 mantenga sus resultados.
- Comprobar que una segunda ejecución no acumule ni duplique registros.
- Dejar visible una muestra de las tablas y los controles SQL para que el estudiante pueda contrastarlos con el archivo de base de datos.
- Actualizar el README, la bitácora y el registro del chat con modelo identificable, tiempos medidos, preguntas, evidencias y correcciones reales.
- Presentar resultados al estudiante y esperar su verificación antes de planificar o ejecutar la Fase 2.

## Entregables previstos de la ejecución aprobada

1. `Taller_5.ipynb`, ampliado con la Fase 1, código, salidas, esquema, explicaciones y decisión de arquitectura.
2. `bi.db`, base SQLite real con las tres tablas del proyecto.
3. `salidas/fase_1/`, con controles, consultas SQL utilizadas y tablas de revisión de la agregación y su cobertura.
4. README, bitácora y registro del chat actualizados.

## Límites y aprobación

La aprobación recibida autoriza solo la Fase 1 descrita. No autoriza imputar CPI o desempleo, alterar MarkDown, simular combustible, elaborar los gráficos finales ni completar las preguntas de comprobación individual que la guía reserva al estudiante.

**Pregunta de aprobación:** ¿Apruebas este plan de la Fase 1 para construir el modelo estrella en SQLite (`bi.db`) y ampliar el notebook con sus verificaciones y explicación de arquitectura?
