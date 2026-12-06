"""Repite el informe y audita los PNG, la integridad y los datos del histograma."""
import base64
import bisect
import csv
import hashlib
import json
from pathlib import Path
import runpy
import sys
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
base = Path(__file__).resolve().parents[1]
salidas = base / "salidas" / "fase_3"
nombres = ["01_evolucion_combustible.png", "02_riesgo_presupuesto.png"]
hashes_antes = {nombre: hashlib.sha256((base / "graficos" / nombre).read_bytes()).hexdigest() for nombre in nombres}
fuentes = ["U4_sales_forecasting_train.csv", "bi.db", "salidas/fase_2/costos_anuales.csv"]
hashes_fuente = {f: hashlib.sha256((base/f).read_bytes()).hexdigest() for f in fuentes}

# El verificador se inicia como proceso nuevo; el ejecutor usa un namespace vacío.
sesion = runpy.run_path(str(base / "_revision" / "ejecutar_notebook.py"))
entorno = sesion["entorno"]
assert not sesion["fallos"]
assert all(hashlib.sha256((base / "graficos" / nombre).read_bytes()).hexdigest() == hashes_antes[nombre] for nombre in nombres)
assert all(hashlib.sha256((base/f).read_bytes()).hexdigest() == h for f,h in hashes_fuente.items())

resumen = json.loads((salidas / "resumen_graficos.json").read_text(encoding="utf-8"))
with (salidas / "frecuencias_histograma.csv").open(encoding="utf-8-sig", newline="") as f:
    intervalos = list(csv.DictReader(f))
bordes = [float(r["Desde_USD"]) for r in intervalos] + [float(intervalos[-1]["Hasta_USD"])]
with (base / "salidas/fase_2/costos_anuales.csv").open(encoding="utf-8-sig", newline="") as f:
    costos = [float(r["Costo_anual_USD"]) for r in csv.DictReader(f)]
conteos = [0]*40
for costo in costos:
    assert bordes[0] <= costo <= bordes[-1]
    indice = min(bisect.bisect_right(bordes,costo)-1,39)
    conteos[indice] += 1
assert conteos == [int(r["Escenarios"]) for r in intervalos]
assert sum(conteos) == 10000
assert resumen["puntos_linea"] == 182
assert resumen["presupuesto_ingenuo_USD"] == 9709555.555555556
assert resumen["presupuesto_recomendado_USD"] == 10999100
assert resumen["riesgo_ingenuo"] == 0.7941 and resumen["cobertura_recomendado"] == 0.9

# Revisar geometría de textos que realmente se dibujan en el rango de ejes.
revision_textos = []
from matplotlib.backends.backend_agg import FigureCanvasAgg
for nombre,fig,ax in [(nombres[0],entorno["fig_linea"],entorno["ax_linea"]),
                      (nombres[1],entorno["fig_hist"],entorno["ax_hist"])]:
    FigureCanvasAgg(fig)  # Matplotlib 3.11 libera el canvas al cerrar la figura.
    fig.canvas.draw()
    renderizador = fig.canvas.get_renderer()
    ancho,alto = fig.canvas.get_width_height()
    textos = list(fig.texts) + list(ax.texts) + [ax.xaxis.label,ax.yaxis.label]
    for eje,limites in [(ax.xaxis,ax.get_xlim()),(ax.yaxis,ax.get_ylim())]:
        textos += [t.label1 for t in eje.get_major_ticks() if limites[0] <= t.get_loc() <= limites[1]]
    cajas = []
    for t in textos:
        if not t.get_visible() or not t.get_text():
            continue
        caja=t.get_window_extent(renderizador)
        assert caja.x0 >= -0.5 and caja.y0 >= -0.5 and caja.x1 <= ancho+0.5 and caja.y1 <= alto+0.5, t.get_text()
        cajas.append((t.get_text(),caja))
    superpuestos=[]
    for i,(ta,ca) in enumerate(cajas):
        for tb,cb in cajas[i+1:]:
            if min(ca.x1,cb.x1)-max(ca.x0,cb.x0)>1 and min(ca.y1,cb.y1)-max(ca.y0,cb.y0)>1:
                superpuestos.append([ta,tb])
    assert not superpuestos, superpuestos
    with Image.open(base / "graficos" / nombre) as imagen:
        assert imagen.size == (2048,768)
        assert imagen.convert("RGB").getpixel((0,0)) == (255,255,255)
    revision_textos.append({"grafico":nombre,"textos_revisados":len(cajas),"textos_cortados":0,"superposiciones":0})

nb = json.loads((base / "Taller_5.ipynb").read_text(encoding="utf-8"))
codigo = [c for c in nb["cells"] if c["cell_type"]=="code"]
assert len(codigo)==45
assert [c["execution_count"] for c in codigo]==list(range(1,46))
assert not any(o["output_type"]=="error" or o.get("name")=="stderr" for c in codigo for o in c["outputs"])
embebidos=[]
for c in codigo:
    for o in c["outputs"]:
        if "image/png" in o.get("data",{}):
            contenido=base64.b64decode(o["data"]["image/png"])
            assert o["metadata"]["image/png"]["width"]==1024
            embebidos.append(hashlib.sha256(contenido).hexdigest())
assert len(embebidos)==2 and sorted(embebidos)==sorted(hashes_antes.values())
for carpeta,archivo in [("fase_0","controles.csv"),("fase_1","controles_modelo.csv"),
                        ("fase_2","controles_simulacion.csv"),("fase_3","controles_graficos.csv")]:
    with (base / "salidas" / carpeta / archivo).open(encoding="utf-8-sig",newline="") as f:
        assert all(r["Cumple"]=="True" for r in csv.DictReader(f))
assert not any(c["id"].startswith("fase4-") for c in nb["cells"])
reporte = {
    "resultado":"Controles satisfactorios",
    "repeticion_png_identicos":True,"fuentes_conservadas":True,
    "celdas_codigo_ejecutadas":len(codigo),"segundos_ultima_ejecucion":sesion["duracion"],
    "imagenes_embebidas_en_notebook":len(embebidos),"pixeles_por_imagen":[2048,768],
    "histograma_verificado_sin_numpy":sum(conteos),"intervalos":len(conteos),
    "revision_textos":revision_textos,
    "controles_fase3":resumen["controles_totales"],
    "factor_geometrico_histograma":resumen["factor_mentira_geometrico_histograma"],
    "hashes_png":hashes_antes,
    "controles_fases_anteriores_cumplen":True,"errores_advertencias":0,
    "revision_visual_asistente":"PNG completos y vista conjunta 1024x768 inspeccionados; contraste de referencia ingenua mejorado.",
    "verificacion_personal_estudiante":"Pendiente", "fase4_iniciada":False,
}
(base / "_revision" / "resultado_verificacion_fase_3.json").write_text(json.dumps(reporte,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(reporte,ensure_ascii=False,indent=2))
