"""Registrar la respuesta recibida y comprobar los ejes sin modificar la simulación."""
import hashlib
import json
from pathlib import Path

import numpy as np

base = Path(__file__).resolve().parents[1]
respuesta = 'Estaría sumando los precios de los 10.000 escenarios para cada semana, obteniendo 52 valores, en lugar del total de las 52 semanas por escenario. ¿Es correcto?'
pregunta3 = '¿Cómo explicarías a la gerencia qué significa que el presupuesto recomendado de US$10.999.100 tenga una cobertura simulada del 90 %?'
feedback = ('Correcta: axis=0 suma las filas para cada columna, por lo que produce 52 valores, uno por semana. '
            'axis=1 suma las 52 semanas dentro de cada escenario y produce 10.000 valores. '
            'Solo esta última suma, multiplicada por el consumo semanal, corresponde al costo anual de cada escenario; '
            'sumar escenarios alternativos no representa un costo anual realizable de la flota.')
protegidos = [base/'bi.db', base/'U4_sales_forecasting_train.csv', base/'Unidad_5.ipynb']
protegidos += list((base/'salidas').rglob('*')) + list((base/'graficos').glob('*.png'))
protegidos = [p for p in protegidos if p.is_file()]
def huellas():
    return {str(p.relative_to(base)): hashlib.sha256(p.read_bytes()).hexdigest() for p in protegidos}
antes = huellas()
with np.load(base/'salidas/fase_2/trayectorias_combustible.npz') as datos:
    precios = datos['precios_USD_galon']
    assert precios.shape == (10000, 52)
    suma_semanal = precios.sum(axis=0)
    suma_escenario = precios.sum(axis=1)
    assert suma_semanal.shape == (52,)
    assert suma_escenario.shape == (10000,)
    assert np.isclose(suma_semanal[0], sum(float(x) for x in precios[:, 0]))
evidencia = {
    'pregunta': 2, 'respuesta_estudiante': respuesta, 'evaluacion': 'Correcta',
    'forma_precios': list(precios.shape), 'forma_suma_axis0': list(suma_semanal.shape),
    'forma_suma_axis1': list(suma_escenario.shape),
    'primera_columna_contrastada_por_bucle': True,
    'prueba': 'Solo lectura y cálculo en memoria después de recibir la respuesta; sin cambiar el modelo.',
    'archivos_oficiales_sin_cambios': antes == huellas(), 'sha256_oficiales': antes,
}
assert evidencia['archivos_oficiales_sin_cambios']
(base/'_revision/comprobacion_practica_fase4_pregunta2.json').write_text(json.dumps(evidencia, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
nbfile = base/'Taller_5.ipynb'
n = json.loads(nbfile.read_text(encoding='utf-8'))
codigo = [c for c in n['cells'] if c['cell_type']=='code']
codigo_antes = json.dumps(codigo, sort_keys=True)
practica = n['metadata']['taller5']['practica_fase4']
assert practica['pregunta_actual'] == 2 and practica['respuesta_estudiante'] is None
practica['historial'].append({
    'numero': 2, 'pregunta': practica['pregunta'], 'respuesta_estudiante': respuesta,
    'retroalimentacion': feedback, 'comprobacion_ejecutada': True,
    'evidencia': '_revision/comprobacion_practica_fase4_pregunta2.json', 'fecha': '2026-12-06',
})
practica.update(pregunta_actual=3, pregunta=pregunta3, respuesta_estudiante=None,
                retroalimentacion=None, comprobacion_ejecutada=False)
n['metadata']['taller5']['estado'] = 'Fases 0–3 cerradas; Fase 4 en práctica: preguntas 1 y 2 correctas, pregunta 3 pendiente; sustentación real sin confirmar'
for c in n['cells']:
    if c.get('id') == 'fase4-011':
        s = ''.join(c['source'])
        s = s.replace('pregunta 1 revisada y pregunta 2 activa', 'preguntas 1 y 2 revisadas y pregunta 3 activa')
        s = s[:s.index('| Registro | Estado |')]
        s += f'''**Respuesta literal del estudiante:** «{respuesta}».

**Retroalimentación:** {feedback}

**Comprobación aislada posterior al intento:** sobre la matriz guardada de 10.000 × 52, `sum(axis=0)` produjo un vector de 52 elementos y `sum(axis=1)` uno de 10.000. La primera columna se contrastó mediante una suma independiente. Solo se calcularon resultados en memoria; código, salidas, base y gráficos oficiales se conservaron. Evidencia: `_revision/comprobacion_practica_fase4_pregunta2.json`.

#### Pregunta 3: interpretación del riesgo

{pregunta3}

| Registro | Estado |
|---|---|
| Respuesta del estudiante a pregunta 3 | Pendiente |
| Retroalimentación de pregunta 3 | Pendiente de recibir la respuesta |
| Pregunta siguiente | Todavía no planteada |

Las respuestas y comprobaciones se incorporaron después de los intentos del estudiante. La pregunta 3 es la única activa. No se califica esto como evaluación del profesor ni como sustentación ya realizada.
'''
        c['source'] = s.splitlines(keepends=True)
    elif c.get('id') == 'fase4-012':
        c['source'] = ''.join(c['source']).replace('pregunta 1 correcta y comprobada; pregunta 2 pendiente', 'preguntas 1 y 2 correctas y comprobadas; pregunta 3 pendiente').splitlines(keepends=True)
    elif c.get('id') == 'fase0-000':
        c['source'] = ''.join(c['source']).replace('pregunta 1 revisada y pregunta 2 pendiente', 'preguntas 1 y 2 revisadas y pregunta 3 pendiente').splitlines(keepends=True)
assert json.dumps([c for c in n['cells'] if c['cell_type']=='code'], sort_keys=True) == codigo_antes
assert len(n['cells']) == 110 and len(codigo) == 45
nbfile.write_text(json.dumps(n, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
for filename in ['README.md', 'plan_fase_4.md', 'registro_chat.md']:
    p = base/filename
    s = p.read_text(encoding='utf-8')
    s = s.replace('pregunta 1 revisada y pregunta 2 pendiente', 'preguntas 1 y 2 revisadas y pregunta 3 pendiente')
    s = s.replace('pregunta 1 respondida correctamente y pregunta 2 pendiente', 'preguntas 1 y 2 respondidas correctamente y pregunta 3 pendiente')
    s = s.replace('pregunta 1 respondida correctamente y comprobada; pregunta 2 pendiente', 'preguntas 1 y 2 respondidas correctamente y comprobadas; pregunta 3 pendiente')
    s = s.replace('La pregunta 2 es la única activa y pide explicar qué se sumaría al cambiar axis=1 por axis=0 en la matriz de precios.', 'La pregunta 2 fue respondida correctamente: axis=0 produce 52 sumas por semana entre escenarios; axis=1 produce 10.000 sumas por escenario entre semanas. La comprobación aislada está registrada. La pregunta 3 es la única activa y aborda la interpretación de la cobertura simulada del 90 %.')
    p.write_text(s, encoding='utf-8')
p = base/'bitacora.md'
s = p.read_text(encoding='utf-8').replace('- Pregunta 2: activa, respuesta pendiente.', '- Pregunta 2: respondida y revisada correctamente; véase su registro posterior.')
s = s.replace('Respuesta y retroalimentación pendientes. No se ejecutó ese cambio ni se adelantó su solución. Se mantiene una sola pregunta activa.', f'''**Respuesta literal recibida:** «{respuesta}».

**Retroalimentación:** {feedback}

**Comprobación aislada posterior al intento:** matriz de precios (10.000, 52); suma axis=0 con forma (52,) y suma axis=1 con forma (10.000,). Primera columna contrastada mediante un bucle. Evidencia: `_revision/comprobacion_practica_fase4_pregunta2.json`. Se comprobaron las huellas de los archivos oficiales y se conservó el código con todas sus salidas. No se repitió la simulación ni se modificó el programa oficial.

### Práctica — pregunta 3

{pregunta3}

Respuesta y retroalimentación pendientes. Esta es la única pregunta activa. Las dos respuestas correctas corresponden a práctica del chat; no se atribuyen ensayo cronometrado, presentación real o evaluación del profesor. Fase 4 sigue abierta y Fase 5 sin iniciar.''')
p.write_text(s, encoding='utf-8')
assert antes == huellas()
print('Pregunta 2 correcta. Formas verificadas: axis=0 (52,), axis=1 (10000,).')
print('Notebook: 110 celdas, 45 de código con salidas idénticas. Archivos oficiales conservados.')
print('Pregunta 3 pendiente; dos respuestas en el historial.')
