"""Verificación independiente desde el CSV, reproducción y restricciones en copias."""
from collections import defaultdict
from contextlib import closing
import csv
from datetime import datetime
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
base = Path(__file__).resolve().parents[1]
ruta = base / "bi.db"
salidas = base / "salidas" / "fase_1"
medidas = ["Temperature", "Fuel_Price", "CPI", "Unemployment"] + [f"MarkDown{i}" for i in range(1, 6)]
huellas_esperadas = {
    "U4_sales_forecasting_train.csv": "4a95fb9cde1ad7239b52065d2ce578a057a407ef3c49ab2a95bae4253df8ba88",
    "Unidad_5.ipynb": "3e44f18d77053bd702ffe2fca163201ccced1ccf9d3cbae797d997730af1d502",
}


def firma_contenido():
    with closing(sqlite3.connect(ruta.as_uri() + "?mode=ro", uri=True)) as con:
        filas = {tabla: con.execute(f"SELECT * FROM {tabla} ORDER BY " + orden).fetchall()
                 for tabla, orden in [("Dim_Calendario", "fecha_key"), ("Dim_Tienda", "tienda_sk"),
                                      ("Fact_Macro_Tienda", "tienda_sk,fecha_key")]}
        return hashlib.sha256(json.dumps(filas, sort_keys=True, allow_nan=False).encode()).hexdigest()


firma_antes = firma_contenido()
resumen_antes = json.loads((salidas / "resumen_fase_1.json").read_text(encoding="utf-8"))
repeticion = subprocess.run([sys.executable, str(base / "_revision" / "ejecutar_notebook.py")],
                            cwd=base, capture_output=True, text=True, encoding="utf-8", check=True)
assert firma_contenido() == firma_antes, "La repetición cambió el contenido del modelo."
assert json.loads((salidas / "resumen_fase_1.json").read_text(encoding="utf-8")) == resumen_antes

with (base / "U4_sales_forecasting_train.csv").open(encoding="utf-8-sig", newline="") as f:
    originales = list(csv.DictReader(f))
indices = {(int(r["Store"]), datetime.strptime(r["Date"], "%d/%m/%Y").date().isoformat()): r for r in originales}
assert len(indices) == 8190
with closing(sqlite3.connect(ruta.as_uri() + "?mode=ro", uri=True)) as con:
    con.row_factory = sqlite3.Row
    tablas = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    assert tablas == ["Dim_Calendario", "Dim_Tienda", "Fact_Macro_Tienda"]
    assert con.execute("PRAGMA application_id").fetchone()[0] == 0x46534935
    assert con.execute("SELECT seq FROM sqlite_sequence WHERE name='Dim_Tienda'").fetchone()[0] == 45
    assert len(con.execute("PRAGMA foreign_key_list(Fact_Macro_Tienda)").fetchall()) == 2
    calendarios = [dict(r) for r in con.execute("SELECT * FROM Dim_Calendario")]
    assert len(calendarios) == 182
    for r in calendarios:
        fecha = datetime.strptime(r["fecha"], "%Y-%m-%d")
        fuente = next(f for (store_id, d), f in indices.items() if d == r["fecha"])
        assert r["fecha_key"] == int(fecha.strftime("%Y%m%d"))
        assert r["semana"] == fecha.isocalendar().week
        assert r["mes"] == fecha.month and r["trimestre"] == (fecha.month-1)//3+1 and r["anio"] == fecha.year
        assert r["es_festivo"] == int(fuente["IsHoliday"] == "TRUE")
    tiendas = [dict(r) for r in con.execute("SELECT * FROM Dim_Tienda")]
    assert len(tiendas) == 45
    assert all(r["fecha_inicio"] == "2010-02-05" and r["fecha_fin"] is None and r["es_actual"] == 1 for r in tiendas)
    hechos = [dict(r) for r in con.execute("""SELECT t.store_id,c.fecha,f.* FROM Fact_Macro_Tienda f
        JOIN Dim_Tienda t USING(tienda_sk) JOIN Dim_Calendario c USING(fecha_key)""")]
    assert len(hechos) == len(indices)
    assert len({(r["store_id"], r["fecha"]) for r in hechos}) == 8190
    valores_comparados, nulos_comparados = 0, 0
    for r in hechos:
        original = indices[(r["store_id"], r["fecha"])]
        for medida in medidas:
            if original[medida] == "NA":
                assert r[medida] is None
                nulos_comparados += 1
            else:
                assert r[medida] is not None
                assert abs(Decimal(str(r[medida])) - Decimal(original[medida])) <= Decimal("1e-10")
                valores_comparados += 1

# Contrastar todos los resúmenes con aritmética decimal del CSV, sin pandas.
grupos = defaultdict(lambda: {"filas": 0, "valores": []})
for (store_id, fecha), fila in indices.items():
    for medida in medidas:
        g = grupos[(store_id, fecha[:7], medida)]
        g["filas"] += 1
        if fila[medida] != "NA":
            g["valores"].append(Decimal(fila[medida]))
with (salidas / "agregados_mensuales_cobertura.csv").open(encoding="utf-8-sig", newline="") as f:
    mensuales = list(csv.DictReader(f))
assert len(mensuales) == len(grupos) == 17010
for r in mensuales:
    g = grupos[(int(r["Store"]), r["Mes"], r["Medida"])]
    n = len(g["valores"])
    assert int(r["Semanas_esperadas"]) == g["filas"] and int(r["Valores_validos"]) == n
    estado = "Sin datos" if n == 0 else "Completa" if n == g["filas"] else "Parcial"
    assert r["Estado"] == estado
    if n == 0:
        assert r["Valor_mensual"] == ""
    else:
        total = sum(g["valores"], Decimal(0))
        esperado = total if r["Medida"].startswith("MarkDown") else total / n
        assert abs(Decimal(r["Valor_mensual"]) - esperado) <= Decimal("1e-8")


def copia_memoria():
    copia = sqlite3.connect(":memory:")
    with closing(sqlite3.connect(ruta.as_uri() + "?mode=ro", uri=True)) as original:
        original.backup(copia)
    copia.execute("PRAGMA foreign_keys=ON")
    return copia


pruebas_restricciones = {}
for nombre, sql in {
    "Clave externa inexistente rechazada": "INSERT INTO Fact_Macro_Tienda(tienda_sk,fecha_key) VALUES(999999,20100205)",
    "Grano duplicado rechazado": "INSERT INTO Fact_Macro_Tienda SELECT * FROM Fact_Macro_Tienda LIMIT 1",
    "Clave de hecho nula rechazada": "INSERT INTO Fact_Macro_Tienda(tienda_sk,fecha_key) VALUES(NULL,20100205)",
    "Vigencia invertida rechazada": "INSERT INTO Dim_Tienda(store_id,fecha_inicio,fecha_fin,es_actual) VALUES(999,'2020-01-01','2019-01-01',0)",
    "Vigencia superpuesta rechazada al insertar": "INSERT INTO Dim_Tienda(store_id,fecha_inicio,fecha_fin,es_actual) VALUES(1,'2011-01-01','2012-01-01',0)",
    "Clave de calendario contradictoria rechazada": "INSERT INTO Dim_Calendario VALUES(20300105,'2030-01-04',1,1,1,2030,0)",
}.items():
    with closing(copia_memoria()) as prueba:
        try:
            prueba.execute(sql)
        except sqlite3.IntegrityError:
            pruebas_restricciones[nombre] = True
        else:
            raise AssertionError(nombre)

with closing(copia_memoria()) as prueba:
    prueba.execute("UPDATE Dim_Tienda SET fecha_fin='2012-01-01',es_actual=0 WHERE store_id=1")
    nueva = prueba.execute("INSERT INTO Dim_Tienda(store_id,fecha_inicio,fecha_fin,es_actual) VALUES(1,'2012-01-01',NULL,1)").lastrowid
    assert nueva != 1
    pruebas_restricciones["Dos versiones no superpuestas aceptadas en copia"] = True
    try:
        prueba.execute("UPDATE Dim_Tienda SET fecha_inicio='2011-12-01' WHERE tienda_sk=?", (nueva,))
    except sqlite3.IntegrityError:
        pruebas_restricciones["Vigencia superpuesta rechazada al actualizar"] = True
    else:
        raise AssertionError("No se rechazó el solapamiento al actualizar.")
    fuera = prueba.execute("""SELECT COUNT(*) FROM Fact_Macro_Tienda f JOIN Dim_Tienda t USING(tienda_sk)
        JOIN Dim_Calendario c USING(fecha_key) WHERE c.fecha<t.fecha_inicio
        OR (t.fecha_fin IS NOT NULL AND c.fecha>=t.fecha_fin)""").fetchone()[0]
    assert fuera > 0
    pruebas_restricciones["Consulta temporal detecta hechos sin reasignar al cambiar vigencia en copia"] = True

huellas = {nombre: hashlib.sha256((base / nombre).read_bytes()).hexdigest() for nombre in huellas_esperadas}
assert huellas == huellas_esperadas
assert firma_contenido() == firma_antes, "Una prueba alteró la base publicada."
nb = json.loads((base / "Taller_5.ipynb").read_text(encoding="utf-8"))
codigos = [c for c in nb["cells"] if c["cell_type"] == "code"]
assert [c["execution_count"] for c in codigos] == list(range(1, len(codigos)+1))
assert not any(o["output_type"] == "error" or o.get("name") == "stderr" for c in codigos for o in c["outputs"])
assert not list(base.glob(".bi_fase1_*.db"))
reporte = {
    "resultado": "Controles satisfactorios",
    "repeticion_desde_carpeta_taller": json.loads(repeticion.stdout.strip()),
    "contenido_y_resumen_identicos_tras_repetir": True,
    "filas_hechos_comparadas_con_csv": len(hechos), "valores_conocidos_comparados": valores_comparados,
    "nulos_comparados": nulos_comparados, "resumenes_mensuales_decimales_comparados": len(mensuales),
    "restricciones_probadas_en_copias": pruebas_restricciones,
    "firma_logica_base": firma_antes, "archivos_originales_sin_cambios": huellas,
    "celdas_codigo_ejecutadas": len(codigos), "errores_advertencias": 0,
    "kernel_jupyter_probado": False, "colab_autenticado_probado": False,
    "fase2_iniciada": False,
}
(base / "_revision" / "resultado_verificacion_fase_1.json").write_text(json.dumps(reporte, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(reporte, ensure_ascii=False, indent=2))
