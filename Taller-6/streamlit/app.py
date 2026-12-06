"""Tablero del Taller 6. Consume exclusivamente las evidencias de la Fase 1."""
from pathlib import Path
import hashlib
import json
import pandas as pd
import plotly.io as pio
import streamlit as st

st.set_page_config(page_title="Transición energética · Taller 6", layout="wide")
DATOS = Path(__file__).resolve().parent / "datos"


def cargar():
    manifest = json.loads((DATOS / "manifest.json").read_text(encoding="utf-8"))
    for nombre, huella in manifest["archivos"].items():
        if hashlib.sha256((DATOS / nombre).read_bytes()).hexdigest() != huella:
            raise ValueError(f"La evidencia {nombre} cambió. Vuelve a generar el tablero desde el cuaderno.")
    return {
        "manifest": manifest,
        "panorama": pio.read_json(DATOS / "panorama_2024.plotly.json"),
        "historico": pio.read_json(DATOS / "historico_candidatos.plotly.json"),
        "top10": pd.read_csv(DATOS / "top10_2024.csv"),
        "candidatos": pd.read_csv(DATOS / "candidatos_seleccionados.csv"),
        "detalle": pd.read_csv(DATOS / "historico_candidatos.csv"),
    }


try:
    datos = cargar()
except (OSError, ValueError, KeyError) as exc:
    st.error(f"No se pueden cargar las evidencias: {exc}")
    st.stop()

def numero(valor, decimales=2):
    return f"{valor:.{decimales}f}".replace(".", ",")


st.title("Dónde invertir con evidencia energética")
st.caption("Datos OWID suministrados por el curso. Comparación de 2024 y evolución de 2014 a 2024.")
st.markdown("**Veredicto: Dinamarca y Finlandia**, entre los tres candidatos analizados, para los dos centros de distribución.")

columnas = st.columns(3)
for columna, fila in zip(columnas, datos["candidatos"].itertuples()):
    with columna:
        st.metric(f"{fila.pais}: participación renovable", f"{numero(fila.renovable_2024_pct, 3)} %",
                  delta=f"{numero(fila.cambio_renovable_pp, 3)} p. p. desde 2014",
                  delta_color="off")
st.caption("Estos porcentajes corresponden a energía primaria. Los gráficos históricos muestran generación eléctrica en TWh.")

panorama, historico, veredicto = st.tabs(["Panorama 2024", "Evolución solar y eólica", "Veredicto"])
config = {"displaylogo": False, "responsive": True,
          "toImageButtonOptions": {"format": "png", "scale": 2}}
with panorama:
    st.plotly_chart(datos["panorama"], theme=None, width="stretch", config=config, key="panorama_fase_1")
    st.caption("Top 10 entre 79 entidades con consumo y participaciones completos. Los segmentos son estimaciones del consumo total por su participación.")
    with st.expander("Consultar las cifras del Top 10"):
        st.dataframe(datos["top10"].rename(columns={
            "pais": "País", "primary_energy_consumption": "Consumo total (TWh)",
            "fossil_share_energy": "Fósil (%)", "renewables_share_energy": "Renovable (%)"
        })[["País", "Consumo total (TWh)", "Fósil (%)", "Renovable (%)"]],
            hide_index=True, width="stretch")

with historico:
    st.plotly_chart(datos["historico"], theme=None, width="stretch", config=config, key="historico_fase_1")
    st.caption("Los tres paneles comparten escala. El selector del gráfico cambia el periodo visible; la leyenda permite ocultar una tecnología.")
    st.subheader("Detalle numérico del candidato")
    pais = st.selectbox("País para consultar sus cifras", datos["candidatos"]["pais"].tolist(), key="pais_detalle")
    st.caption("La selección cambia la tabla inferior. El gráfico conserva los tres países para facilitar la comparación.")
    detalle = datos["detalle"].loc[datos["detalle"]["pais"].eq(pais), ["year", "solar_electricity", "wind_electricity"]]
    st.dataframe(detalle.rename(columns={"year": "Año", "solar_electricity": "Solar (TWh)",
                                         "wind_electricity": "Eólica (TWh)"}),
                 hide_index=True, width="stretch")

with veredicto:
    st.subheader("Recomendación para los 500 millones de dólares")
    st.markdown(datos["manifest"]["veredicto"])
    comparacion = datos["candidatos"][["pais", "renovable_2024_pct", "cambio_renovable_pp", "solar_2024_twh", "eolica_2024_twh"]].copy()
    comparacion["Solar + eólica (TWh)"] = comparacion["solar_2024_twh"] + comparacion["eolica_2024_twh"]
    st.dataframe(comparacion.rename(columns={"pais": "País", "renovable_2024_pct": "Renovable 2024 (%)",
        "cambio_renovable_pp": "Aumento desde 2014 (p. p.)", "solar_2024_twh": "Solar (TWh)",
        "eolica_2024_twh": "Eólica (TWh)"}), hide_index=True, width="stretch")
    st.markdown("**Criterio de selección:** avance renovable, nivel alcanzado y generación observada. "
                "Antes de ejecutar el capital se deben validar suministro y costos de cada ubicación.")

st.caption("Caso académico. Los datos y las figuras coinciden con la Fase 1 del cuaderno.")


