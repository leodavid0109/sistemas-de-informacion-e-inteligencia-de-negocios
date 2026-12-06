"""Contrasta las salidas con el CSV mediante la biblioteca estándar."""
from collections import Counter
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
base = Path(__file__).resolve().parents[1]
salidas = base / "salidas" / "fase_0"
antes = json.loads((salidas / "resumen_fase_0.json").read_text(encoding="utf-8"))

# El primer recorrido se hizo desde la carpeta superior. Este segundo usa Taller 5.
resultado = subprocess.run([sys.executable, str(base / "_revision" / "ejecutar_notebook.py")],
                           cwd=base, capture_output=True, text=True, encoding="utf-8", check=True)
despues = json.loads((salidas / "resumen_fase_0.json").read_text(encoding="utf-8"))
assert antes == despues, "El diagnóstico cambió al ejecutar desde Taller 5."

with (base / "U4_sales_forecasting_train.csv").open(newline="", encoding="utf-8-sig") as f:
    filas = list(csv.DictReader(f))
fechas = [datetime.strptime(fila["Date"], "%d/%m/%Y") for fila in filas]
assert len(filas) == despues["filas"] == 8190
assert len({fila["Store"] for fila in filas}) == despues["tiendas"] == 45
assert len(set(fechas)) == despues["semanas"] == 182
assert all(fecha.weekday() == 4 for fecha in fechas)
assert min(fechas).date().isoformat() == despues["fecha_minima"]
assert max(fechas).date().isoformat() == despues["fecha_maxima"]
assert len({(fila["Store"], fila["Date"]) for fila in filas}) == len(filas)

marcadores = {"", "NA", "N/A", "NULL", "NaN"}
nulos = {col: sum(fila[col].strip() in marcadores for fila in filas) for col in filas[0]}
assert nulos == despues["faltantes_por_columna"]
assert sum(all(v.strip() not in marcadores for v in fila.values()) for fila in filas) == despues["filas_completas_solo_diagnostico"]

with (salidas / "faltantes_por_mes.csv").open(encoding="utf-8-sig", newline="") as f:
    mensuales = list(csv.DictReader(f))
for col, total in nulos.items():
    if total:
        assert sum(int(fila["Faltantes"]) for fila in mensuales if fila["Columna"] == col) == total

huellas_esperadas = {
    "U4_sales_forecasting_train.csv": "4a95fb9cde1ad7239b52065d2ce578a057a407ef3c49ab2a95bae4253df8ba88",
    "Unidad_5.ipynb": "3e44f18d77053bd702ffe2fca163201ccced1ccf9d3cbae797d997730af1d502",
}
huellas = {nombre: hashlib.sha256((base / nombre).read_bytes()).hexdigest() for nombre in huellas_esperadas}
assert huellas == huellas_esperadas, "Un archivo original cambió."

nb = json.loads((base / "Taller_5.ipynb").read_text(encoding="utf-8"))
codigos = [celda for celda in nb["cells"] if celda["cell_type"] == "code"]
assert nb["nbformat"] == 4 and nb["nbformat_minor"] == 5
assert len({c["id"] for c in nb["cells"]}) == len(nb["cells"])
assert [c["execution_count"] for c in codigos] == list(range(1, len(codigos) + 1))
assert not any(o["output_type"] == "error" for c in codigos for o in c["outputs"])
assert not any(o.get("name") == "stderr" for c in codigos for o in c["outputs"])
for c in codigos:
    compile("".join(c["source"]), "notebook", "exec")

# Comprobar que una ruta manual incorrecta no activa otra fuente silenciosamente.
celda_local = "".join(next(c for c in codigos if 'candidatas =' in "".join(c["source"]))["source"])
try:
    exec(celda_local, {"Path": Path, "MODO_CARGA": "local", "RUTA_LOCAL": base / "_revision" / "ruta_que_no_existe",
                      "NOMBRE_CSV": "U4_sales_forecasting_train.csv"})
except FileNotFoundError:
    ruta_incorrecta_detectada = True
else:
    raise AssertionError("Una ruta manual inexistente no produjo el error esperado.")

reporte = {
    "resultado": "Controles satisfactorios",
    "ejecucion_segunda_carpeta": json.loads(resultado.stdout.strip()),
    "resultados_identicos_desde_carpeta_superior_y_taller": antes == despues,
    "conteos_fechas_nulos_contrastados_con_csv_sin_pandas": True,
    "totales_mensuales_reconciliados": True,
    "originales_sin_modificaciones": huellas,
    "notebook_v4_celdas_codigo": len(codigos),
    "errores_o_advertencias_guardadas": 0,
    "ruta_manual_inexistente_rechazada": ruta_incorrecta_detectada,
    "colab_autenticado_probado": False,
    "kernel_jupyter_probado": False,
}
(base / "_revision" / "resultado_verificacion_fase_0.json").write_text(json.dumps(reporte, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(reporte, ensure_ascii=False, indent=2))
