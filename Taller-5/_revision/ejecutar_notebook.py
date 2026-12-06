"""Ejecuta celdas Python en un proceso limpio sin exigir un kernel Jupyter.

Captura stdout/stderr y el valor de la última expresión de cada celda,
guardando los resultados reales como salidas estándar de un notebook v4.
No implementa magias, widgets ni el protocolo de un kernel Jupyter.
"""
import ast
import base64
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import sys
import time
import traceback

sys.stdout.reconfigure(encoding="utf-8")
base = Path(__file__).resolve().parents[1]
archivo = base / "Taller_5.ipynb"
nb = json.loads(archivo.read_text(encoding="utf-8"))
inicio = time.perf_counter()
entorno = {"__name__": "__main__"}
contador = 0
fallos = []
for celda in nb["cells"]:
    if celda["cell_type"] == "code":
        celda["outputs"] = []
        celda["execution_count"] = None
for indice, celda in enumerate(nb["cells"]):
    if celda["cell_type"] != "code":
        continue
    contador += 1
    celda["outputs"] = []
    celda["execution_count"] = contador
    salida, errores = io.StringIO(), io.StringIO()
    try:
        arbol = ast.parse("".join(celda["source"]), filename=f"{archivo.name}:celda-{indice}")
        expresion = arbol.body.pop() if arbol.body and isinstance(arbol.body[-1], ast.Expr) else None
        with redirect_stdout(salida), redirect_stderr(errores):
            exec(compile(arbol, f"{archivo.name}:celda-{indice}", "exec"), entorno)
            valor = eval(compile(ast.Expression(expresion.value), f"{archivo.name}:celda-{indice}", "eval"), entorno) if expresion else None
        if salida.getvalue():
            celda["outputs"].append({"output_type": "stream", "name": "stdout", "text": salida.getvalue().splitlines(keepends=True)})
        if errores.getvalue():
            celda["outputs"].append({"output_type": "stream", "name": "stderr", "text": errores.getvalue().splitlines(keepends=True)})
        if valor is not None:
            datos = {"text/plain": repr(valor).splitlines(keepends=True)}
            metadatos_salida = {}
            if hasattr(valor, "to_html"):
                datos["text/html"] = valor.to_html(index=valor.index.name is not None, border=0).splitlines(keepends=True)
            if hasattr(valor, "_repr_png_"):
                png = valor._repr_png_()
                if isinstance(png, tuple):
                    png, metadatos_png = png
                    metadatos_salida["image/png"] = metadatos_png
                datos["image/png"] = base64.b64encode(png).decode("ascii")
            celda["outputs"].append({"output_type": "execute_result", "execution_count": contador, "metadata": metadatos_salida, "data": datos})
    except Exception as exc:
        fallos.append({"celda": indice, "error": str(exc)})
        celda["outputs"].append({"output_type": "error", "ename": type(exc).__name__, "evalue": str(exc), "traceback": traceback.format_exc().splitlines()})
        break

duracion = round(time.perf_counter() - inicio, 3)
nb["metadata"]["taller5"].update({"estado": entorno.get("ESTADO_INFORME", "Ejecutado; revisión del estudiante pendiente") if not fallos else "Error de ejecución",
    "metodo_ejecucion": "Celdas Python secuenciales en proceso nuevo; no kernel Jupyter",
    "ultima_ejecucion_utc": datetime.now(timezone.utc).isoformat(), "segundos_ejecucion": duracion,
    "celdas_ejecutadas": contador, "fallos": fallos})
if "platform" in entorno:
    nb["metadata"]["language_info"]["version"] = entorno["platform"].python_version()
archivo.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"celdas_ejecutadas": contador, "segundos": duracion, "fallos": fallos}, ensure_ascii=False))
if fallos:
    raise SystemExit(1)
