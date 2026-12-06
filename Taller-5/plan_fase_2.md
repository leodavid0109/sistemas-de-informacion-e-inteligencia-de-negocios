# Plan de Fase 2 — Monte Carlo del presupuesto de combustible

**Estado: Fase 2 cerrada expresamente por el estudiante el 6 de diciembre de 2026, después de verificar resultados y controles. Fase 3 planificada, pendiente de aprobación y sin ejecución.**

**Cierre recibido:** «Ya verifiqué los resultados y controles de la simulación. Demos por cerrada la Fase 2». Se registra su verificación general sin inventar procedimientos personales adicionales.

**Aprobación recibida:** «Apruebo el plan de la Fase 2. Ejecuta la simulación con la semilla 20261206, amplía el notebook, actualiza el registro y muéstrame los resultados para verificarlos antes de pasar a la Fase 3».

Se conserva a continuación la planificación previa. Las evidencias ejecutadas están en el notebook, `salidas/fase_2/` y la bitácora.

## Objetivo y antecedentes

Estimar la distribución del gasto anual de combustible, compararla con el presupuesto ingenuo y recomendar un presupuesto con aproximadamente 90 % de cobertura bajo los supuestos del modelo. Corresponde al criterio «Simulación Monte Carlo y decisión» de la rúbrica (18 %) y aporta evidencia de supervisión y reproducibilidad.

El estudiante cerró la Fase 1 el 6 de diciembre de 2026, después de comunicar que verificó tablas y conteos de `bi.db` en VS Code. No se le atribuyen comprobaciones específicas adicionales que no haya mencionado.

Se usará `bi.db` como fuente analítica. Se conservarán el CSV, las tres tablas y la política de nulos. CPI, Unemployment y MarkDown no intervienen en esta simulación; no se imputarán ni se eliminarán filas por sus ausencias.

## Parámetros propuestos

| Parámetro | Valor | Interpretación |
|---|---:|---|
| Consumo semanal | 50.000 galones | Total de la flota, no de cada tienda |
| Horizonte | 52 semanas | Semanas futuras del ejercicio, a partir del último registro |
| Escenarios | 10.000 | Trayectorias completas de precios |
| Semilla | 20261206 | Repetibilidad con el mismo entorno |
| Precio inicial P0 | Último promedio semanal | Promedio de las 45 tiendas en la fecha final |
| Cambios para muestreo | Todo el historial disponible | Selección independiente y con reemplazo |
| Cobertura objetivo | 90 % | Recomendación basada en P90 |

Se mantendrán las rutas local y Colab del notebook y las dependencias pandas y numpy ya previstas. Se registrarán versiones y generador utilizado además de la semilla.

## Paso 1. Construir la serie de combustible desde SQLite

Consultar hechos y calendario, agrupar `Fuel_Price` por fecha y ordenar cronológicamente. Guardar el promedio, la cantidad de valores conocidos y las tiendas distintas por semana.

Comprobar 182 fechas, 45 tiendas y 45 precios válidos por fecha, sin saltos semanales, faltantes, precios no finitos o no positivos. Contrastar la serie con el promedio calculado directamente del CSV como verificación independiente.

El promedio asignará igual peso a cada tienda porque no se conoce el reparto del consumo de la flota por zona. P0 será el último promedio de la serie, no la última fila del archivo. La conexión para consultar será de lectura; la simulación no modificará la base.

## Paso 2. Describir los cambios porcentuales históricos

Calcular `r_t = P_t / P_(t-1) - 1`. Se esperan **181 cambios** a partir de los 182 precios. Solo el cambio de la primera semana queda indefinido; no se elimina esa observación del modelo estrella.

Usar cambios decimales para el cálculo: 0,02 representa 2 %. Mostrar promedio, desviación estándar muestral (`ddof=1`), mínimo, máximo, tamaño de muestra y ejemplos fechados. Documentar la distribución en la bitácora. No imponer una distribución normal ni sustituir los cambios por una tendencia fija.

## Paso 3. Calcular el presupuesto ingenuo

`B_ingenuo = P0 × 50.000 × 52`

Explicar que asume el mismo precio durante las 52 semanas. El gasto anual se expresa en **US$**, dado el precio en US$ por galón. No se multiplica el consumo por 45 ni se convierte a otra moneda.

En esta planificación todavía no se calculó el valor de P0 ni del presupuesto.

## Paso 4. Generar 10.000 trayectorias de 52 semanas

Crear un generador local con semilla 20261206. Para cada escenario y semana, seleccionar un cambio histórico de manera independiente y con reemplazo (bootstrap).

Actualizar acumulativamente:

`P_(i,0) = P0`

`P_(i,k) = P_(i,k-1) × (1 + r_(i,k)), para k = 1,...,52`

Para cada trayectoria calcular:

`C_i = 50.000 × suma(P_(i,1),...,P_(i,52))`

**Convención temporal:** P0 es el punto de partida, no una semana de gasto futuro. La semana 1 aplica el primer cambio antes de calcular su costo. No se sumará una semana 53 ni se aplicarán cambios sin acumularlos.

Guardar las trayectorias y la información de muestreo. Mostrar solo una muestra pequeña como tabla. El histograma y la elección de los dos gráficos se reservan para Fase 3.

## Paso 5. Resumir la distribución y recomendar

Calcular costo promedio, P5, P50 y P95 solicitados por la guía, además de P90 para la recomendación. Explicitar el método de percentiles con interpolación lineal.

Calcular la probabilidad estimada de sobrecosto como proporción de escenarios con `C_i > B_ingenuo`. Mostrar la cobertura empírica del presupuesto recomendado, usando la proporción de costos menores o iguales a ese importe.

Conservar cifras completas en los cálculos y distinguir el redondeo de presentación. Si se ajusta mediante redondeo la cifra recomendada, informar ese ajuste y calcular la cobertura del importe efectivamente propuesto.

Redactar la decisión en lenguaje de negocio y con su riesgo: «Bajo estos supuestos, en aproximadamente uno de cada diez años simulados el gasto superaría este presupuesto». La cobertura describe la simulación, no garantiza un resultado real. No confundir P90 con P95.

## Paso 6. Explicar supuestos y limitaciones

Vincular al menos un supuesto que podría fallar con su efecto sobre la decisión. Documentar:

- Representatividad de los cambios de 2010–2013 para las 52 semanas del ejercicio.
- Independencia y distribución constante de los cambios: el muestreo no preserva automáticamente rachas, estacionalidad o dependencia temporal.
- Consumo constante de 50.000 galones por semana.
- Promedio simple de tiendas como aproximación al precio que paga la flota.
- Ausencia de una regla adicional de reversión a la media o de límites económicos al precio.

No cambiar el periodo de calibración, añadir cotas de precios ni introducir otro modelo sin plantearlo como cambio de alcance. La comparación conceptual con un año estable no se convertirá aquí en la respuesta individual que la guía reserva al estudiante.

## Paso 7. Verificar antes de presentar resultados

- Confirmar 10.000 escenarios, 52 semanas futuras por escenario y 10.000 costos anuales.
- Comprobar precios positivos y resultados finitos y sin faltantes.
- Verificar que los cambios procedan del historial y se acumulen multiplicativamente.
- Recalcular independientemente varias trayectorias y sus costos para detectar errores de índice o consumo.
- Probar por separado cambios cero: sus 52 semanas deben reproducir el presupuesto ingenuo. Es una prueba de la fórmula, no una sustitución del historial real.
- Comprobar P5 ≤ P50 ≤ P90 ≤ P95 y probabilidades entre 0 y 1.
- Repetir con la misma semilla y verificar igualdad de resultados en el mismo entorno.
- Comprobar que la simulación no alteró la base ni el CSV.
- Ejecutar el notebook completo desde un proceso limpio y conservar los controles de las fases anteriores.
- Presentar resultados al estudiante y esperar su revisión antes de preparar o ejecutar Fase 3.

## Entregables previstos tras aprobar

1. `Taller_5.ipynb`, ampliado con parámetros, consultas, código, resultados, explicación y recomendación.
2. `salidas/fase_2/serie_combustible_semanal.csv` y la consulta SQL utilizada.
3. `salidas/fase_2/cambios_semanales.csv`.
4. `salidas/fase_2/costos_anuales.csv`, con un costo por escenario.
5. Trayectorias e información de muestreo en un archivo numérico comprimido, con lectura documentada.
6. `salidas/fase_2/resumen_simulacion.json` y tabla de controles: parámetros, semilla, versiones, resultados y supuestos.
7. README, bitácora y registro del chat actualizados, distinguiendo controles del asistente y verificaciones del estudiante.

## Alcance de la aprobación

La aprobación recibida autoriza solo la Fase 2 descrita; no cambia nulos o MarkDown ni da inicio a Fase 3. No se requieren gráficos finales en esta fase.

**Pregunta de aprobación:** ¿Apruebas este plan de la Fase 2 para simular 10.000 escenarios de 52 semanas, con semilla 20261206, y ampliar el notebook con los controles y la recomendación de presupuesto?
