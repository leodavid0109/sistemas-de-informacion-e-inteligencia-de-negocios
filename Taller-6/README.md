# Taller 6: estado de la entrega

Actualizado el 6 de diciembre de 2026.

## Archivos

| Archivo | Uso y estado |
| --- | --- |
| [Vivas_Dallos_Leonard_David_Taller_6.ipynb](entrega/Vivas_Dallos_Leonard_David_Taller_6.ipynb) | Versión final local, publicada sin modificar. Tiene 70 celdas, incluidas 32 de código ejecutadas y sin errores. |
| [Unidad_6.ipynb](Unidad_6.ipynb) | Cuaderno de trabajo de 72 celdas. Conserva además el pitch de práctica de 60–90 segundos y las tres ideas para la exposición. |
| [estado_entrega.json](estado_entrega.json) | Tamaños, huellas SHA-256 y alcance de las comprobaciones. |

La versión de entrega es más reciente que el cuaderno de trabajo. Se retiraron
de ella únicamente las dos celdas de texto con el pitch y las ideas para exponer
(`t6-f3-002` y `t6-f3-003`). El código, sus salidas y las demás celdas coinciden.
Se conserva esta edición; el material de práctica sigue disponible en el cuaderno
de trabajo. La tabla de rúbrica de la entrega aún menciona ese material de apoyo.

## Contenido y revisión

Los cuadernos incluyen la preparación de datos, la elección de 2024, los dos
gráficos interactivos, la selección de Dinamarca, Lituania y Finlandia, la
explicación de RLS y RBAC, el veredicto a favor de Dinamarca y Finlandia, la
reflexión, la bitácora y el anexo de Streamlit.

La revisión técnica ejecutó las 32 celdas de código en un kernel limpio sin
CSV externo: la fuente se restauró con la huella esperada y no hubo errores.
El contraste independiente aprobó 33 comprobaciones, incluidos 30 segmentos
del panorama y 66 puntos históricos. Ambas figuras conservan interactividad
y respaldo visual PNG. Las celdas de código y sus salidas de la versión final
publicada son idénticas a las de ese cuaderno verificado.

La sustentación, la revisión personal de la reflexión y los formularios de
autoevaluación y coevaluación requieren participación del estudiante.
La preparación documental no equivale a haber realizado esas actividades.

## Ejecutar el cuaderno

1. Descargar el archivo `.ipynb` de entrega y abrirlo en Colab o Jupyter.
2. En un entorno local, instalar las dependencias de `Taller-6/requirements.txt`
   en el mismo entorno de Python que utiliza el kernel.
3. Ejecutar las celdas de arriba hacia abajo. La carga local es la opción
   seleccionada. Si falta `U1_owid_energy_data.csv`, se restaura desde la copia
   comprimida incluida en el cuaderno y se verifica su SHA-256.
4. La primera alternativa de carga mediante Drive se conserva desactivada.
   Para usarla, ajustar su configuración en el cuaderno.

Para consultar las salidas guardadas no hace falta ejecutar el análisis.
Algunos visores de GitHub pueden limitar la vista previa por el tamaño del
archivo; en ese caso, descargarlo y abrirlo en Colab o Jupyter.

## Tablero en la nube

[Abrir el tablero publicado](https://taller6-transicion-energetica.streamlit.app/).

La aplicación usa las mismas figuras y tablas de la Fase 1. El cuaderno incluye
el enlace y una vista con `embed=true`. Su alternativa de servidor local queda
desactivada por defecto. El despliegue utiliza la rama `main` y el archivo
`Taller-6/streamlit/app.py`; las dependencias del servicio están en el
`requirements.txt` de la raíz del repositorio.
