# Sistemas de Información e Inteligencia de Negocios

Repositorio de trabajos de la materia. La primera aplicación corresponde al
Taller 6: tableros de control y storytelling con datos de transición energética.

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

## Ejecutar localmente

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
