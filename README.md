# Sistemas de Información e Inteligencia de Negocios

Repositorio de trabajos de la materia. Incluye el Taller 5 de modelado dimensional,
simulación y decisión de presupuesto, y el Taller 6 de tableros y storytelling
con datos de transición energética.

## Taller 5 — Modelo estrella y presupuesto de combustible

**Informe reproducible:** [Taller_5.ipynb](Taller-5/Taller_5.ipynb). El estudiante comunicó
autorización para entregar este notebook en reemplazo del PDF del informe.
Las Fases 0–5 de preparación están cerradas; las respuestas individuales,
la actualización final en Drive y la entrega mantienen su estado
en [pendientes_entrega.md](Taller-5/pendientes_entrega.md).

El taller construye un modelo estrella real en SQLite: 182 fechas, 45 versiones
iniciales de tienda y 8.190 hechos. Simula 10.000 escenarios de 52 semanas con
semilla 20261206 y consumo semanal de 50.000 galones para toda la flota.
Recomienda **US$10.999.100**, con cobertura del 90 % dentro de la simulación;
la cobertura está condicionada a sus supuestos y no garantiza el gasto real.

La carpeta contiene el CSV original, `bi.db`, el cuaderno de apoyo original,
salidas y consultas SQL, trayectorias, los dos gráficos, tres capturas de aprobación,
planes, bitácora, registro del chat y referencias del módulo. El notebook conserva
sus resultados y las imágenes embebidas. No se distribuyen bibliotecas instaladas
o cachés.

**Carpeta del proyecto en Drive:** [abrir carpeta](https://drive.google.com/drive/folders/1rslViVXFeobgo2o7LFGjIR3rsXADOlUe?usp=sharing). Acceso para personas de
la organización, validado internamente por el estudiante.

**Instrucciones completas:** [README del Taller 5](Taller-5/README.md) y
[contenido de entrega](Taller-5/CONTENIDO_ENTREGA.md).

Para ejecutarlo, usar un entorno separado del tablero del Taller 6:

```bash
cd Taller-5
python -m pip install -r requirements.txt
```

Abrir `Taller_5.ipynb` en VS Code con Jupyter, o en Jupyter con ese entorno como
kernel. Mantener `MODO_CARGA = "local"`, el CSV junto al notebook y esta carpeta
como directorio de trabajo; ejecutar las celdas en orden. El README describe
también Colab/Drive, la reconstrucción protegida de SQLite y las comprobaciones.
El repositorio es una copia del proyecto; no acredita por sí solo entrega en Moodle
ni acceso a la carpeta de Drive. El [anexo del chat](Taller-5/anexos/chat_taller5.md) ya está incorporado, con
124 mensajes en 29 turnos y su corte documentado; hay también una copia JSON.

## Taller 6

**Entrega final:** [Vivas_Dallos_Leonard_David_Taller_6.ipynb](Taller-6/entrega/Vivas_Dallos_Leonard_David_Taller_6.ipynb).
Se entrega el archivo `.ipynb`. Incluye las salidas guardadas y la fuente
original comprimida para reproducir el análisis sin adjuntar el CSV.

**Tablero publicado:** [Transición energética · Taller 6](https://taller6-transicion-energetica.streamlit.app/).

El [estado de la entrega y las instrucciones del cuaderno](Taller-6/README.md)
distingue la versión final del cuaderno de trabajo con el material de práctica oral.

El tablero compara el consumo de energía primaria de 2024 entre las 79 entidades
con las tres métricas completas y muestra la generación solar y eólica de
Dinamarca, Lituania y Finlandia durante 2014–2024. El veredicto recomienda
Dinamarca y Finlandia, según el criterio energético del ejercicio.

Los porcentajes describen energía primaria y los valores históricos, generación
eléctrica en TWh. El ranking no representa un censo mundial exhaustivo.
Los segmentos de consumo se estiman a partir del total y su participación.

## Estructura

- `Taller-5/`: informe, datos, base SQLite, resultados, evidencias y documentación del Taller 5.
- `Taller-6/entrega/`: archivo final para subir a la plataforma de la materia.
- `Taller-6/Unidad_6.ipynb`: cuaderno de trabajo completo, con el pitch de práctica.
- `Taller-6/estado_entrega.json`: huellas de los archivos y alcance de la revisión.
- `Taller-6/requirements.txt`: dependencias para ejecutar el cuaderno.
- `Taller-6/streamlit/app.py`: aplicación de Streamlit.
- `Taller-6/streamlit/datos/`: dos figuras de Plotly y tres tablas de la Fase 1,
  junto con el manifiesto de integridad y el veredicto.
- `requirements.txt`: versiones verificadas de las dependencias.
- `.streamlit/config.toml`: presentación y configuración general.

Las evidencias derivan del archivo `U1_owid_energy_data.csv` suministrado por
el curso. El manifiesto registra su SHA-256 y las huellas de las evidencias.
Las figuras conservan los mismos datos, escalas y tooltips del cuaderno.

## Ejecutar localmente el tablero del Taller 6

Usar Python 3.12 y, desde la raíz del repositorio, ejecutar:

```bash
python -m pip install -r requirements.txt
python -m streamlit run Taller-6/streamlit/app.py
```

## Publicar en Streamlit Community Cloud

1. Conectar este repositorio desde https://share.streamlit.io/.
2. Seleccionar la rama `main`.
3. Indicar `Taller-6/streamlit/app.py` como archivo principal.
4. Seleccionar Python 3.12 en las opciones avanzadas.
5. Desplegar. La aplicación no necesita secretos ni acceso a Drive.

La URL del despliegue puede mostrarse dentro de Colab con el parámetro
`?embed=true`. El tablero queda independiente del entorno temporal de Colab.
Su disponibilidad sigue las condiciones de Streamlit Community Cloud.

Este repositorio contiene el cuaderno y los archivos de la aplicación académica.
Los demás trabajos se incorporarán en carpetas separadas cuando se solicite.
