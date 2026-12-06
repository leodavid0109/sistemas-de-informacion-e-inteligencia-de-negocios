# Taller 5 — informe reproducible

El informe es `Taller_5.ipynb`. El estudiante comunicó autorización para entregarlo en reemplazo del PDF. Se utiliza Codex en lugar de Antigravity, con aprobación independiente antes de ejecutar cada fase.

**Estado:** Fases 0–5 cerradas por el estudiante en el chat. Reflexión personal validada. Informe y proyecto locales preparados; pendientes reales en `pendientes_entrega.md` y en 5.3 del notebook. Ensayo cronometrado no reportado; sustentación real y entrega sin confirmar. Datos, código y resultados conservados.

## Archivos

- `Taller_5.ipynb`: resultados de Fases 0–3, materiales de Fase 4 y metacognición de Fase 5; 119 celdas totales, 45 de código, dos gráficos y tres capturas de aprobación embebidos. Las nuevas secciones de preparación son documentales.
- `bi.db`: base SQLite real, con las tres tablas del modelo estrella.
- `U4_sales_forecasting_train.csv`: fuente original; no modificarla.
- `Unidad_5.ipynb`: cuaderno de apoyo original, conservado; no es necesario ejecutarlo.
- `plan_fase_0.md`: planificación y constancia de aprobación.
- `plan_fase_1.md`: planificación aprobada y constancia del estado de ejecución.
- `plan_fase_2.md`: planificación aprobada y estado de ejecución de la simulación.
- `plan_fase_3.md`: planificación visual aprobada y estado de ejecución.
- `plan_fase_4.md`: planificación aprobada y preparación cerrada por el estudiante.
- `plan_fase_5.md`: metacognición revisada y fase cerrada.
- `pendientes_entrega.md`: lista de acciones que faltan para la entrega, separadas de las fases cerradas.
- `bitacora.md`: evidencia de supervisión, resultados y correcciones.
- `registro_chat.md`: acuerdos e intercambios, con identificación del modelo, tiempos y preguntas.
- `salidas/fase_0/`: nueve tablas CSV de evidencia y `resumen_fase_0.json`.
- `salidas/fase_1/`: ocho tablas CSV, esquema SQL, consultas de control y agregación mensual, y `resumen_fase_1.json`.
- `salidas/fase_2/`: ocho CSV, consulta SQL de la serie, trayectorias comprimidas y `resumen_simulacion.json`.
- `graficos/`: los dos PNG del informe.
- `salidas/fase_3/`: frecuencias del histograma, controles y `resumen_graficos.json`.
- `_revision/`: fuentes de las utilidades de preparación y comprobación y resultados de revisión. El notebook no depende de ellas para ejecutarse; no se distribuyen bibliotecas ni cachés.
- `evidencias/`: tres capturas originales y su manifiesto; también están embebidas en el notebook.
- `referencias/`: diapositivas de Módulo 5 suministradas para el taller.
- `CONTENIDO_ENTREGA.md` y `MANIFIESTO_ENTREGA.json`: selección de archivos y huellas de la copia organizada.
- `anexos/`: exportación de mensajes del chat en Markdown y JSON, con procedencia, corte y alcance documentados.

## Opción 1: ejecución local — seleccionada

1. Conserva el notebook y el CSV en esta carpeta.
2. Usa Python 3.10 o superior. Instala las dependencias en tu entorno si no están disponibles:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Abre el notebook en VS Code con soporte de Jupyter o en tu instalación habitual de Jupyter. Selecciona el kernel del entorno donde instalaste las dependencias. El archivo de requisitos incluye el kernel; no instala la interfaz JupyterLab. Si necesitas esa interfaz, puedes instalarla con `python -m pip install jupyterlab` y abrirla con `python -m jupyter lab`.
4. Deja `MODO_CARGA = "local"`. Abre Jupyter o VS Code con esta carpeta como directorio de trabajo: el CSV está junto al notebook. En GitHub o después de clonar, entra primero en `Taller-5`; en la carpeta para Drive, entra en `Taller_5`. Desde otra ubicación, configura `RUTA_LOCAL` con la ruta completa de la carpeta que contiene el CSV.
5. Reinicia el kernel y ejecuta todas las celdas de arriba hacia abajo. No debes omitir manualmente las celdas de Colab: se omiten mediante el selector.
6. Comprueba las tablas de controles y faltantes. Guarda el notebook para conservar sus resultados.

Se vuelven a generar las evidencias de `salidas/fase_0/` a `salidas/fase_3/` y las dos imágenes en `graficos/`. La Fase 1 reconstruye `bi.db` como instantánea del CSV original; las Fases 2 y 3 conservan sus fuentes al simular y representar. Las dimensiones y hechos se construyen primero en memoria, se validan y se publican desde un temporal de esta carpeta. No se duplica la carga de una ejecución anterior.

Si `bi.db` no está identificada como base de este proyecto o ya contiene versiones históricas adicionales, el notebook se detiene sin reemplazarla. El proceso actual reproduce la carga inicial; no es un proceso incremental para incorporar cambios de atributos de tienda.

## Opción 2: Google Colab mediante Drive

1. Copia el CSV original y el notebook a la carpeta de Drive elegida para el taller.
2. Abre el notebook en Google Colab.
3. Cambia `MODO_CARGA` a `"colab"` y configura `RUTA_DRIVE` con la ubicación real del CSV en tu Drive. La ruta incluida es un ejemplo tomado de la organización del material del curso; ajústala a tu cuenta.
4. Ejecuta todas las celdas y autoriza el montaje de Drive cuando Google lo solicite.
5. Revisa los resultados y guarda el notebook. Las tablas se escribirán bajo `salidas/fase_0/` dentro de la carpeta indicada de Drive.

Esta alternativa adapta el montaje de Drive y la ruta compartida del Taller 4. No se requiere subir archivos en cada ejecución mediante un selector del navegador: la lectura se hace desde Drive. La conexión autenticada no se probó durante la preparación local del informe.

## Entorno y método usados para la revisión

La ejecución guardada se realizó con Python 3.12.16, pandas 3.0.1 y numpy 2.3.5. Los requisitos permiten versiones compatibles; `resumen_fase_0.json` registra las versiones realmente utilizadas en cada ejecución.

El entorno de preparación de Codex no incluye un kernel Jupyter. Se ejecutaron las celdas de código, en orden, en un proceso Python nuevo y se capturaron sus salidas de texto y tablas HTML en el formato estándar del notebook. No se afirma haber probado la interfaz de Jupyter ni la autenticación de Google. El cuaderno utiliza Python común, sin magias, widgets ni dependencias ocultas de las utilidades de preparación.

Si deseas repetir esa comprobación desde una terminal con las dependencias de cálculo instaladas, desde esta carpeta puedes ejecutar:

```powershell
python _revision/ejecutar_notebook.py
```

Esto también actualiza las salidas guardadas del notebook. No ejecutes la utilidad de construcción sobre una versión que hayas editado: está destinada a la preparación inicial, no a conservar modificaciones posteriores.

## Resultado y política de calidad

- Referencias de control: 8.190 filas, 45 tiendas, 182 semanas, del 5 de febrero de 2010 al 26 de julio de 2013, todas correspondientes a viernes.
- Los nulos se conservan como ausencia de dato; no se rellenan ni se eliminan filas.
- La huella SHA-256 permite comprobar que la fuente no cambió.
- Los porcentajes en las tablas de faltantes están en escala 0–100.
- Las verificaciones personales del estudiante se registrarán cuando las comunique; no equivalen a los controles automáticos.

La base dimensional `bi.db` ya está generada. La carpeta compartida de entrega fue aportada y validada internamente por el estudiante; la captura del plan aprobado ya está incorporada; el inventario actualizado está en 5.3 del notebook.

## Revisión de la Fase 1

En el notebook, las secciones 1.3 y 1.4 muestran controles y tablas reales; 1.5 explica SCD tipo 2 con un ejemplo ficticio separado; 1.6 muestra agregación y cobertura; 1.7 contiene la decisión de arquitectura en dos párrafos.

La base tiene 182 filas de calendario, 45 versiones iniciales de tienda y 8.190 hechos. Los 18 controles cumplen. Se contrastaron desde el CSV, sin pandas, los 49.670 valores conocidos y 24.040 nulos de las nueve medidas, así como los 17.010 agregados mensuales mediante aritmética decimal. Una segunda ejecución completa desde la carpeta Taller 5 conservó el mismo contenido sin duplicados.

Se probaron claves externas, duplicados y vigencias en copias en memoria; la base publicada no fue modificada por esas pruebas. Los resultados técnicos están en `_revision/resultado_verificacion_fase_1.json`. Estas comprobaciones corresponden al asistente. El estudiante confirmó posteriormente la revisión de tablas y conteos desde VS Code y cerró la Fase 1; no detalló otras verificaciones personales.

Las claves externas deben habilitarse en cada nueva conexión SQLite que escriba datos (`PRAGMA foreign_keys=ON`); el notebook lo hace en sus conexiones de construcción y comprobación. Para revisar sin otra aplicación basta con ejecutar las consultas incluidas en el notebook. Los archivos `.sql` de `salidas/fase_1/` permiten consultar los controles por separado; el esquema de creación corresponde a una base nueva y no debe ejecutarse encima de tablas existentes.

## Revisión y repetición de la Fase 2

Ejecuta todo el notebook en orden. La sección 2.1 contiene los parámetros: 10.000 escenarios, 52 semanas futuras, 50.000 galones semanales para toda la flota y semilla 20261206. El generador es PCG64 y los percentiles usan interpolación lineal. Las versiones efectivas se guardan en el resumen JSON.

La serie semanal y sus 181 cambios están en 2.2–2.3; el presupuesto ingenuo en 2.4; las trayectorias en 2.5; las métricas en 2.6; los controles en 2.7; la recomendación y supuestos en 2.8–2.9. P0 es el último promedio y no cuenta como una semana adicional de gasto.

Resultados de la ejecución: presupuesto ingenuo US$9.709.555,56; promedio US$10.206.205,35; P90 US$10.999.099,90; recomendación US$10.999.100,00 (P90 redondeado hacia arriba al dólar entero). El presupuesto ingenuo se supera en 79,41 % de escenarios y el recomendado tiene 90 % de cobertura empírica. Son resultados condicionados a los supuestos del ejercicio.

Los 30 controles cumplen. Se repitió el notebook completo en un proceso nuevo y se obtuvieron exactamente los mismos índices, precios y costos. La revisión independiente recalculó las 10.000 trayectorias y sus 520.000 precios desde el CSV, comprobó percentiles y probabilidades y preservó los originales y la base. Se mantiene la limitación de ejecución secuencial Python sin prueba de una interfaz Jupyter o autenticación Colab.

Para leer las trayectorias en una celda después de definir la ruta del taller:

```python
datos = np.load(carpeta_datos / "salidas" / "fase_2" / "trayectorias_combustible.npz", allow_pickle=False)
precios = datos["precios_USD_galon"]   # 10.000 filas × 52 semanas.
indices = datos["indices_bootstrap"]  # Base cero sobre los 181 cambios históricos.
costos = datos["costos_USD"]           # Un costo anual por escenario.
datos.close()
```

Las probabilidades del JSON usan escala 0–1; los porcentajes en `metricas_simulacion.csv` usan 0–100. Los costos y trayectorias mantienen precisión completa; las cifras legibles del informe se redondean solo para presentación. La tabla de costos no incluye un gasto por P0. El histograma y la evolución histórica ya están incorporados en Fase 3.

## Revisión y reproducción de Fase 3

Las secciones 3.1–3.7 contienen selección de preguntas, argumentos de descarte, gráficos y controles. Se eligieron evolución del combustible y distribución del costo anual para priorizar la decisión de presupuesto; se dejaron fuera la relación CPI–desempleo y el ranking de desempleo, con su justificación.

Matplotlib 3.11.2 se preparó dentro de `_revision/dependencias`, conservando numpy 2.3.5 y pandas 3.0.1. Si el entorno no tiene Matplotlib, el notebook intenta utilizar esa instalación local. En otro entorno instala `requirements.txt`; no es necesario incluir la carpeta de dependencias y la caché de preparación en una entrega si el lector instala esas bibliotecas. El notebook no ejecuta instalaciones automáticamente. La caché gráfica se guarda dentro del proyecto y se usa Agg, sin abrir ventanas.

Los archivos finales son `graficos/01_evolucion_combustible.png` y `graficos/02_riesgo_presupuesto.png`, de 2048 × 768 píxeles cada uno. Se muestran también como salidas PNG embebidas en el notebook a 1024 píxeles de ancho; la lectura del informe guardado no depende de abrir sus rutas. Una representación de Jupyter estándar permite verlas al volver a ejecutar las celdas.

Se comprobaron 182 puntos históricos y 10.000 escenarios repartidos en 40 intervalos iguales, sin recortar extremos. Los 41 controles cumplen. El factor geométrico del histograma es aproximadamente 1, comparando la variación relativa de alturas desde cero con la variación relativa de frecuencias. No se interpreta como garantía de toda percepción posible de un gráfico.

La referencia ingenua se hizo discontinua con tono neutro oscuro e intersticios blancos para distinguirla sobre las barras azules; el recomendado permanece en ámbar. Se revisaron los PNG completos y una vista conjunta de 1024 × 768, con 33 textos dentro del lienzo y sin superposiciones detectadas. Esta revisión no fue una prueba física en un iPad ni una verificación del estudiante.

Una repetición del notebook desde proceso limpio produjo PNG idénticos y completó 45 celdas de código en 3,137 segundos, sin errores ni advertencias. Los resultados numéricos de Fases 0–2 se mantienen. Las métricas completas continúan en Fase 2: las etiquetas «US$9,71 M» y «US$11,00 M» solo abrevian sus valores para lectura.

El archivo `_revision/resultado_verificacion_fase_3.json` conserva la auditoría adicional. Los materiales de Fase 4 están preparados; la práctica y la sustentación real tienen estados separados, descritos a continuación.

## Preparación y práctica de Fase 4

Las secciones 4.1–4.3 contienen ficha de cifras, esquema orientativo de 80 segundos y resumen del pitch para el informe. No representan un ensayo medido ni un guion para leer en clase. La sección 4.4 contiene el mapa de navegación y fragmentos extraídos del código real, con entradas, salidas, dimensiones y unidades.

La sección 4.6 conserva la respuesta correcta del estudiante a la pregunta 1 y su comprobación aislada: con 55.000 galones y los mismos precios, el recomendado hipotético sería US$12.099.010. Los resultados oficiales no se alteraron. La pregunta 2 fue respondida correctamente: axis=0 produce 52 sumas por semana entre escenarios; axis=1 produce 10.000 sumas por escenario entre semanas. La comprobación aislada está registrada. La pregunta 3 fue respondida correctamente: 90 % de cobertura en la simulación y 10 % de superación, sin garantizar el gasto real. Se contrastaron 9.000 escenarios cubiertos y 1.000 que exceden el presupuesto. La pregunta 4 fue respondida correctamente: el historial podría dejar de ser representativo y subestimar el riesgo ante aumentos extraordinarios. La revisión fue conceptual, sin ejecutar un choque. La pregunta 5 fue respondida correctamente: contexto histórico y distribución de costos permiten fundamentar la decisión. La pregunta 6 fue respondida correctamente: los descartes se justifican por su menor relación directa con esta decisión de presupuesto. La ronda de seis preguntas está completada y no hay otra pregunta de práctica activa. El estudiante cerró después la Fase 4 sin reportar contenido o duración del ensayo. La Fase 5 incluye la experiencia personal comunicada y una reflexión revisada y validada por el estudiante.

La sección 4.7 distingue materiales preparados, práctica, ensayo cronometrado y sustentación real. Se recibieron y revisaron seis respuestas de práctica correctas; no hay duración de ensayo o evaluación del profesor reportadas. La comprobación individual sigue reservada al estudiante. La Fase 5 fue revisada y cerrada expresamente por el estudiante.

La preparación incorporó únicamente Markdown: las 45 celdas de código y sus salidas se conservaron idénticas, sin ejecutar de nuevo la simulación o los gráficos. Se comprobaron las huellas de los archivos de datos y figuras. Las cifras de la ficha y el resumen corresponden a las fases cerradas con semilla 20261206; si en el futuro se aprueba cambiar sus parámetros habrá que revisar también este material escrito.

## Fase 5 — Reflexión validada y fase cerrada

La sección 5 conserva la respuesta original del estudiante. La sección 5.1 contiene una redacción basada en esa experiencia, 5.2 contrasta las verificaciones personales con los registros y 5.3 presenta el inventario de entrega. El estudiante confirmó que la reflexión representa su experiencia y cerró la fase. Los ajustes concretos que no detalló no se atribuyen a su intervención.

Pendientes principales: comprobación individual por el estudiante; actualización de la versión final en Drive; revisión de la versión final, confirmación de sustentación y entrega en Moodle. GitHub está publicado; la subida a Drive y el acceso organizacional fueron validados por el estudiante.

## Bitácora resumida y evidencia de aprobación

La bitácora resumida está consolidada dentro del notebook después de Fase 5 y antes de comprensión individual. Reúne solicitudes, resultados, verificaciones personales, fechas, nulos, conteos, semilla, métricas y ajustes con su autoría. La sección contigua contiene tres capturas reales aportadas por el estudiante: inicio del plan previo de Fase 2, parámetros y aprobación expresa (intercambios 8–9 del registro). Están embebidas como adjuntos Markdown; los originales se conservan en `evidencias/`, sin modificaciones, con un manifiesto de huellas.

## Exportación del chat — anexo incorporado

Se exportaron 124 mensajes en 29 turnos desde la lectura del chat de la aplicación. La [transcripción Markdown](anexos/chat_taller5.md) y el [JSON estructurado](anexos/chat_taller5.json) están enlazados en el notebook. Corte: 06/12/2026 17:35:00, America/Bogota. La exportación incluye mensajes del estudiante y Codex; los mensajes posteriores al corte no se incluyen. `registro_chat.md` mantiene la síntesis y los tiempos medidos, sin sustituir esta transcripción. Las capturas y la bitácora se conservan.

## Repositorio y distribución del Taller 5

[Repositorio de la materia](https://github.com/leodavid0109/sistemas-de-informacion-e-inteligencia-de-negocios) · [Carpeta Taller-5](https://github.com/leodavid0109/sistemas-de-informacion-e-inteligencia-de-negocios/tree/main/Taller-5).

Este proyecto tiene sus propios requisitos en `Taller-5/requirements.txt`. Utiliza un entorno separado del tablero del Taller 6; los requisitos de la raíz del repositorio se conservan para ese tablero.

La copia para Drive se prepara como `entrega/Taller_5/`, acompañada de `Taller_5_proyecto.zip`. Es un paquete preparado, con pendientes individuales y de publicación documentados; no acredita que la entrega esté realizada. El ZIP no reemplaza el notebook que se subirá según la autorización recibida.

En la copia distribuida no se incluyen bibliotecas instaladas, cachés, entornos virtuales ni otras carpetas de la materia. Se conserva el material fuente del Taller 5, las salidas y las evidencias. La exportación del chat ya está incorporada; las copias y sus manifiestos se actualizaron para incluirla.

## Comprobación de la carpeta organizada

Se ejecutaron las 45 celdas de código desde una copia aislada de esta estructura, en un proceso Python nuevo. No hubo errores; se reprodujeron exactamente las métricas, arrays de simulación y los dos PNG, conservando los tres adjuntos de capturas. La prueba utilizó las bibliotecas ya preparadas del entorno; para ejecutar en otro equipo se instalan los requisitos. El detalle está en `_revision/resultado_revision_carpeta_entrega.json`. La prueba no acredita una interfaz Jupyter o autenticación Colab.

## Estado de publicación en GitHub

El Taller 5 está publicado en `main`, con acceso público verificado sin autenticación. Se contrastaron los archivos mediante sus identificadores de contenido de Git; el Taller 6 y su configuración se conservaron. La referencia de la primera revisión está en `_revision/publicacion_github_taller5.json`. El estudiante confirmó la subida a Drive y el acceso para personas de la organización. Su enlace está incorporado al notebook y la documentación.

## Carpeta compartida en Drive

[Abrir carpeta del proyecto](https://drive.google.com/drive/folders/1rslViVXFeobgo2o7LFGjIR3rsXADOlUe?usp=sharing). **Acceso:** personas de la organización propietaria. El estudiante confirmó que la validó internamente y pidió asumirla como funcional. Se conserva esa validación sin afirmar acceso público externo. La copia local y el ZIP incorporan el enlace; sus cambios posteriores no se suben automáticamente a Drive. Se debe reemplazar en Drive el ZIP previo por el actualizado para incluir los anexos; si allí se mantiene una carpeta descomprimida, actualizar su contenido completo.

## Qué reemplazar en Drive tras incorporar el anexo

Si se subió `Taller_5_proyecto.zip`, reemplazar ese archivo por el ZIP actualizado de `entrega/`. Si hay una carpeta descomprimida, actualizarla con todo el contenido de `entrega/Taller_5/` para conservar enlaces y manifiesto. Los archivos de datos y gráficos no cambiaron. Si se publicó el notebook por separado, reemplazar también `Taller_5.ipynb`. La lista de cambios de esta revisión se conserva en `REEMPLAZOS_DRIVE.md`.
