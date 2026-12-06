"""Contrasta serie, trayectorias, métricas y repetición con un cálculo independiente."""
from collections import defaultdict
import csv
from datetime import datetime
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import statistics
import subprocess
import sys
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
base = Path(__file__).resolve().parents[1]
salidas = base / "salidas" / "fase_2"
archivo_npz = salidas / "trayectorias_combustible.npz"
resumen = json.loads((salidas / "resumen_simulacion.json").read_text(encoding="utf-8"))
with np.load(archivo_npz, allow_pickle=False) as datos:
    arrays_antes = {nombre: datos[nombre] for nombre in datos.files}
hash_bd_antes = hashlib.sha256((base / "bi.db").read_bytes()).hexdigest()

# Repetir el notebook completo en un proceso nuevo desde Taller 5.
repeticion = subprocess.run([sys.executable, str(base / "_revision" / "ejecutar_notebook.py")],
                            cwd=base, capture_output=True, text=True, encoding="utf-8", check=True)
assert json.loads((salidas / "resumen_simulacion.json").read_text(encoding="utf-8")) == resumen
with np.load(archivo_npz, allow_pickle=False) as datos:
    assert set(datos.files) == set(arrays_antes)
    assert all(np.array_equal(datos[nombre], valor) for nombre, valor in arrays_antes.items())
assert hashlib.sha256((base / "bi.db").read_bytes()).hexdigest() == hash_bd_antes

with (base / "U4_sales_forecasting_train.csv").open(encoding="utf-8-sig", newline="") as f:
    originales = list(csv.DictReader(f))
por_semana = defaultdict(list)
tiendas = defaultdict(set)
for fila in originales:
    fecha = datetime.strptime(fila["Date"], "%d/%m/%Y").date().isoformat()
    por_semana[fecha].append(Decimal(fila["Fuel_Price"]))
    tiendas[fecha].add(int(fila["Store"]))
fechas = sorted(por_semana)
assert len(fechas) == 182
assert all(len(por_semana[d]) == len(tiendas[d]) == 45 for d in fechas)
precios_decimales = [sum(por_semana[d], Decimal(0)) / 45 for d in fechas]
cambios_decimales = [precios_decimales[i] / precios_decimales[i-1] - 1 for i in range(1, len(fechas))]
cambios = [float(v) for v in cambios_decimales]
precio_inicial = float(precios_decimales[-1])
with (salidas / "serie_combustible_semanal.csv").open(encoding="utf-8-sig", newline="") as f:
    serie_guardada = list(csv.DictReader(f))
assert [r["Fecha"] for r in serie_guardada] == fechas
assert all(abs(Decimal(r["Precio_promedio_USD_galon"]) - p) <= Decimal("1e-12") for r,p in zip(serie_guardada, precios_decimales))
assert np.allclose(arrays_antes["cambios_historicos"], cambios, rtol=0, atol=1e-15)
assert abs(float(resumen["precio_inicial_USD_galon"]) - precio_inicial) <= 1e-12
estadisticas = {"promedio": statistics.mean(cambios), "desviacion_muestral": statistics.stdev(cambios),
                "minimo": min(cambios), "maximo": max(cambios)}
assert all(abs(resumen["estadisticas_cambios_decimales"][k] - v) <= 1e-15 for k,v in estadisticas.items())

indices = arrays_antes["indices_bootstrap"]
precios = arrays_antes["precios_USD_galon"]
costos = arrays_antes["costos_USD"]
assert indices.shape == precios.shape == (10000,52)
assert costos.shape == (10000,)
assert int(arrays_antes["semilla"]) == resumen["semilla"] == 20261206
assert float(arrays_antes["consumo_semanal_galones"]) == 50000
generador = np.random.Generator(np.random.PCG64(20261206))
indices_reconstruidos = generador.integers(0,181,size=(10000,52),dtype=np.int64)
assert np.array_equal(indices, indices_reconstruidos)

# Recalcular cada semana de todas las trayectorias mediante bucles y el CSV decimal.
max_error_precio = 0.0
max_error_costo = 0.0
costos_bucle = []
for i, seleccion in enumerate(indices.tolist()):
    precio = precio_inicial
    gasto = 0.0
    for semana, j in enumerate(seleccion):
        precio *= 1.0 + cambios[j]
        gasto += precio * 50000
        max_error_precio = max(max_error_precio, abs(precio - float(precios[i,semana])))
    costos_bucle.append(gasto)
    max_error_costo = max(max_error_costo, abs(gasto - float(costos[i])))
assert max_error_precio <= 1e-12
assert max_error_costo <= 1e-6

with (salidas / "costos_anuales.csv").open(encoding="utf-8-sig", newline="") as f:
    costos_csv = list(csv.DictReader(f))
assert len(costos_csv) == 10000
assert [int(r["Escenario"]) for r in costos_csv] == list(range(1,10001))
assert all(abs(float(r["Costo_anual_USD"]) - float(v)) <= 1e-8 for r,v in zip(costos_csv,costos))

ordenados = sorted(costos_bucle)
def percentil_independiente(q):
    posicion = (len(ordenados)-1) * q
    inferior = math.floor(posicion)
    superior = math.ceil(posicion)
    return ordenados[inferior] + (ordenados[superior] - ordenados[inferior]) * (posicion-inferior)

for nombre,q in [("P5_USD",0.05),("P50_USD",0.50),("P90_USD",0.90),("P95_USD",0.95)]:
    assert abs(percentil_independiente(q) - resumen[nombre]) <= 1e-6
assert abs(statistics.mean(costos_bucle) - resumen["costo_promedio_USD"]) <= 1e-6
ingenuo = precio_inicial * 50000 * 52
assert abs(ingenuo - resumen["presupuesto_ingenuo_USD"]) <= 1e-6
recomendado = math.ceil(percentil_independiente(0.90))
assert recomendado == resumen["presupuesto_recomendado_USD"]
assert sum(c > ingenuo for c in costos_bucle) / 10000 == resumen["probabilidad_superar_ingenuo"]
assert sum(c <= recomendado for c in costos_bucle) / 10000 == resumen["cobertura_recomendado"]

for carpeta,archivo in [("fase_0","controles.csv"),("fase_1","controles_modelo.csv"),("fase_2","controles_simulacion.csv")]:
    with (base / "salidas" / carpeta / archivo).open(encoding="utf-8-sig", newline="") as f:
        controles = list(csv.DictReader(f))
    assert all(r["Cumple"] == "True" for r in controles)

huellas_esperadas = {
    "U4_sales_forecasting_train.csv": "4a95fb9cde1ad7239b52065d2ce578a057a407ef3c49ab2a95bae4253df8ba88",
    "Unidad_5.ipynb": "3e44f18d77053bd702ffe2fca163201ccced1ccf9d3cbae797d997730af1d502",
}
assert all(hashlib.sha256((base/nombre).read_bytes()).hexdigest()==valor for nombre,valor in huellas_esperadas.items())
nb = json.loads((base / "Taller_5.ipynb").read_text(encoding="utf-8"))
codigo = [c for c in nb["cells"] if c["cell_type"]=="code"]
assert [c["execution_count"] for c in codigo] == list(range(1,len(codigo)+1))
assert not any(o["output_type"]=="error" or o.get("name")=="stderr" for c in codigo for o in c["outputs"])
assert not any(c["id"].startswith("fase3-") for c in nb["cells"])
reporte = {
    "resultado":"Controles satisfactorios",
    "segunda_ejecucion":json.loads(repeticion.stdout.strip()),
    "arrays_y_resumen_identicos":True,
    "serie_contrastada_con_csv_decimal":182,"cambios_contrastados":181,
    "trayectorias_recalculadas_por_bucles_desde_csv":10000,
    "precios_semanales_contrastados":520000,
    "max_error_precio_USD_galon":max_error_precio,"max_error_costo_USD":max_error_costo,
    "percentiles_y_probabilidades_verificados_independientemente":True,
    "controles_fases_anteriores_cumplen":True,
    "originales_y_base_sin_cambios":True,
    "celdas_codigo_ejecutadas":len(codigo),"errores_advertencias":0,
    "kernel_jupyter_probado":False,"colab_autenticado_probado":False,
    "fase3_iniciada":False,
}
(base / "_revision" / "resultado_verificacion_fase_2.json").write_text(json.dumps(reporte,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(reporte,ensure_ascii=False,indent=2))
