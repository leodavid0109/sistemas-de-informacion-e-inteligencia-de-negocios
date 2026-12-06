"""Organiza copias de entrega sin modificar datos ni ejecutar el notebook.

La fuente es la carpeta de trabajo Taller 5. No copia entornos, bibliotecas,
cachés, archivos temporales ni la propia carpeta de entrega de forma recursiva.
"""
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import zipfile

BASE = Path(__file__).resolve().parents[1]
WORKSPACE = BASE.parent
REPO = WORKSPACE / '_publicacion_taller5' / 'repositorio'
DRIVE = BASE / 'entrega' / 'Taller_5'
DEST_REPO = REPO / 'Taller-5'
URL_REPO = 'https://github.com/leodavid0109/sistemas-de-informacion-e-inteligencia-de-negocios'
URL_TALLER = URL_REPO + '/tree/main/Taller-5'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def actualizar_documentos():
    path = BASE / 'Taller_5.ipynb'
    nb = json.loads(path.read_text(encoding='utf-8'))
    previous_code = json.dumps([c for c in nb['cells'] if c['cell_type'] == 'code'], sort_keys=True)
    if not any(c.get('id') == 'entrega-repositorio' for c in nb['cells']):
        nb['cells'].insert(1, {
            'cell_type': 'markdown', 'id': 'entrega-repositorio', 'metadata': {},
            'source': (
                '## Repositorio del proyecto y carpeta de entrega\n\n'
                f'- [Repositorio de la materia en GitHub]({URL_REPO}).\n'
                f'- [Material del Taller 5 en el repositorio]({URL_TALLER}).\n'
                '- [Descripción y ejecución del Taller 5](README.md).\n'
                '- [Inventario de archivos de entrega](CONTENIDO_ENTREGA.md).\n\n'
                'El código, el informe, la base SQLite, las salidas, las evidencias y los documentos de supervisión '
                'se organizan en `Taller-5/` dentro del repositorio. La carpeta preparada para Drive conserva esos '
                'mismos archivos. El enlace público de Drive se incorporará cuando esté disponible; el enlace '
                'de GitHub no se presenta como sustituto de ese requisito.\n\n'
                'Las Fases 0–5 están cerradas, pero las respuestas de comprensión individual y la entrega real '
                'mantienen su estado propio. La exportación íntegra del chat se reserva como último paso '
                'de preparación y todavía no se incluye.\n'
            ).splitlines(keepends=True),
        })
    for cell in nb['cells']:
        if cell['id'] == 'fase5-003':
            source = ''.join(cell['source'])
            source = source.replace(
                '| Carpeta compartida en Drive | Enlace público de proyecto aún no incorporado; acceso no verificado | Incorporar el enlace y comprobar sus permisos de lectura |',
                '| Carpeta compartida en Drive | Carpeta local organizada y ZIP disponibles; publicación y acceso de Drive no verificados | Subir la carpeta, incorporar el enlace y comprobar lectura sin autenticar |',
            )
            if '| Repositorio GitHub del Taller 5 |' not in source:
                source = source.replace('| Prueba de enlaces de entrega |',
                    f'| Repositorio GitHub del Taller 5 | [Repositorio]({URL_TALLER}) enlazado desde el notebook; integración organizada en Taller-5/ | Verificar la publicación remota al completar la integración |\n| Prueba de enlaces de entrega |')
            cell['source'] = source.splitlines(keepends=True)
        elif cell['id'] == 'fase0-032':
            source = ''.join(cell['source']).replace(
                '- Diapositivas suministradas: `Modulo5_SistemasInformacion_v3.pdf`,',
                '- Diapositivas suministradas: [Módulo 5](referencias/Modulo5_SistemasInformacion_v3.pdf),',
            )
            cell['source'] = source.splitlines(keepends=True)
    nb['metadata']['taller5'].setdefault('repositorio', {}).update(
        {'url': URL_REPO, 'taller': URL_TALLER, 'carpeta': 'Taller-5'})
    assert previous_code == json.dumps([c for c in nb['cells'] if c['cell_type'] == 'code'], sort_keys=True)
    write(path, json.dumps(nb, ensure_ascii=False, indent=1) + '\n')

    readme = (BASE / 'README.md').read_text(encoding='utf-8')
    readme = readme.replace('117 celdas totales', '118 celdas totales')
    readme = readme.replace(
        '- `_revision/`: utilidades de preparación y comprobación. El notebook no depende de ellas para su ejecución en Jupyter o Colab.',
        '- `_revision/`: fuentes de las utilidades de preparación y comprobación y resultados de revisión. El notebook no depende de ellas para ejecutarse; no se distribuyen bibliotecas ni cachés.\n'
        '- `evidencias/`: tres capturas originales y su manifiesto; también están embebidas en el notebook.\n'
        '- `referencias/`: diapositivas de Módulo 5 suministradas para el taller.\n'
        '- `CONTENIDO_ENTREGA.md` y `MANIFIESTO_ENTREGA.json`: selección de archivos y huellas de la copia organizada.\n'
        '- `anexos/README.md`: espacio documentado para la exportación final del chat, todavía pendiente.',
    )
    readme = readme.replace(
        '4. Deja `MODO_CARGA = "local"`. Si la carpeta de trabajo es `Taller 5` o su carpeta superior, la ruta se encuentra automáticamente. Desde otra ubicación, configura `RUTA_LOCAL` con la ruta completa de esta carpeta.',
        '4. Deja `MODO_CARGA = "local"`. Abre Jupyter o VS Code con esta carpeta como directorio de trabajo: el CSV está junto al notebook. En GitHub o después de clonar, entra primero en `Taller-5`; en la carpeta para Drive, entra en `Taller_5`. Desde otra ubicación, configura `RUTA_LOCAL` con la ruta completa de la carpeta que contiene el CSV.',
    )
    if '## Repositorio y distribución del Taller 5' not in readme:
        readme += (
            '\n## Repositorio y distribución del Taller 5\n\n'
            f'[Repositorio de la materia]({URL_REPO}) · [Carpeta Taller-5]({URL_TALLER}).\n\n'
            'Este proyecto tiene sus propios requisitos en `Taller-5/requirements.txt`. Utiliza un entorno separado '
            'del tablero del Taller 6; los requisitos de la raíz del repositorio se conservan para ese tablero.\n\n'
            'La copia para Drive se prepara como `entrega/Taller_5/`, acompañada de `Taller_5_proyecto.zip`. '
            'Es un paquete preparado, con pendientes individuales y de publicación documentados; no acredita '
            'que la entrega esté realizada. El ZIP no reemplaza el notebook que se subirá según la autorización recibida.\n\n'
            'En la copia distribuida no se incluyen bibliotecas instaladas, cachés, entornos virtuales ni otras '
            'carpetas de la materia. Se conserva el material fuente del Taller 5, las salidas y las evidencias. '
            'La exportación final del chat se agregará al final y luego se actualizarán las copias y sus manifiestos.\n'
        )
    write(BASE / 'README.md', readme)
    pendientes = (BASE / 'pendientes_entrega.md').read_text(encoding='utf-8').replace('117 celdas', '118 celdas')
    pendientes = pendientes.replace(
        '| 4 | Preparar la carpeta del proyecto en Drive con los archivos del proyecto y permisos de lectura para quien tenga el vínculo | Publicación y permisos no verificados.',
        '| 4 | Subir a Drive la carpeta local preparada y habilitar lectura para quien tenga el vínculo | Copia organizada en entrega/Taller_5/ y ZIP preparados; publicación y permisos no verificados.',
    )
    if '## Carpeta organizada y repositorio' not in pendientes:
        pendientes += (
            '\n## Carpeta organizada y repositorio\n\n'
            'La preparación local se encuentra en `entrega/Taller_5/` y `entrega/Taller_5_proyecto.zip`. '
            'El manifiesto y `CONTENIDO_ENTREGA.md` describen qué se distribuye. '
            f'El notebook enlaza el [repositorio del Taller 5]({URL_TALLER}). '
            'La publicación de GitHub se verificará por separado; no se presenta como prueba de acceso a Drive. '
            'La exportación del chat sigue siendo el último paso de preparación.\n'
        )
    write(BASE / 'pendientes_entrega.md', pendientes)


def preparar_fuentes():
    chat_exportado = (BASE / 'anexos/chat_taller5.md').is_file() and (BASE / 'anexos/chat_taller5.json').is_file()
    referencias = BASE / 'referencias'
    referencias.mkdir(exist_ok=True)
    origen = WORKSPACE / 'Modulo5_SistemasInformacion_v3.pdf'
    destino = referencias / origen.name
    if destino.exists():
        assert sha(destino) == sha(origen)
    else:
        shutil.copyfile(origen, destino)
    write(BASE / '.gitattributes', '# Conservar byte por byte datos, cuadernos y manifiestos de este taller.\n* -text\n')
    write(BASE / '.gitignore', '\n'.join([
        '_revision/dependencias/', '_revision/cache_matplotlib/', '__pycache__/', '*.py[cod]',
        '.ipynb_checkpoints/', '.venv/', 'venv/', '.env', '.env.*', 'entrega/', '*.tmp', '',
    ]))
    write(BASE / '_revision' / 'README.md',
        '# Utilidades y evidencias de preparación\n\n'
        'El notebook es el código principal y se ejecuta sin estas utilidades después de instalar los requisitos. '
        '`ejecutar_notebook.py` permite la comprobación secuencial Python descrita en el README, sin afirmar '
        'que sea un kernel Jupyter. `verificar_fase*.py` contiene controles independientes.\n\n'
        'Los archivos `crear_*`, `ampliar_*`, `preparar_*` y `registrar_*` documentan la construcción histórica; '
        'no deben ejecutarse sobre una versión editada del informe porque pueden reescribir secciones. '
        '`preparar_entrega_final.py` es una utilidad de organización del espacio de trabajo original, '
        'no un requisito para ejecutar el análisis en la copia descargada.\n\n'
        'Se distribuyen fuentes y resultados de revisión, sin paquetes instalados, cachés o archivos temporales.\n')
    if chat_exportado:
        exportacion = json.loads((BASE / 'anexos/chat_taller5.json').read_text(encoding='utf-8'))
        anexo_readme = (
            '# Anexo — Exportación del chat\n\n'
            '[Transcripción legible en Markdown](chat_taller5.md) · [Datos estructurados en JSON](chat_taller5.json).\n\n'
            f"Se exportaron {exportacion['completitud']['mensajes']} mensajes en {exportacion['completitud']['turnos']} turnos "
            f"del chat «{exportacion['titulo']}». Corte: {exportacion['fecha_corte_utc']}. "
            'Proceden de la lectura de mensajes de la aplicación, con paginación agotada; no se reconstruyeron desde la bitácora.\n\n'
            'Incluyen mensajes del estudiante, comentarios y respuestas de Codex y referencias a las tres capturas '
            'aportadas. No se exportan llamadas de herramientas, comandos ni elementos de razonamiento. '
            'Los mensajes posteriores al corte y la respuesta final de esta operación no están incluidos.\n\n'
            'Las rutas y enlaces dentro de los mensajes se conservan como aparecían en su momento y pueden apuntar '
            'a versiones locales anteriores. Para abrir la versión vigente del proyecto, usar el README principal.\n\n'
            '`registro_chat.md` continúa siendo la síntesis de seguimiento con modelo, tiempos y decisiones. '
            'Esta transcripción y el JSON son el anexo complementario, sin reemplazar las capturas o la bitácora. '
            'Los archivos se incluyen en el manifiesto y el ZIP; no completan las respuestas individuales de comprensión.\n'
        )
    else:
        anexo_readme = (
        '# Anexo del chat — pendiente para el último paso\n\n'
        'El estudiante acordó obtener la exportación real de este chat al finalizar la preparación de entrega. '
        'Cuando exista, conservar aquí el archivo original exportado y añadir un enlace real desde el notebook. '
        'Actualizar el manifiesto, el ZIP, la copia de Drive y el repositorio después de incorporarlo.\n\n'
        'Este archivo no es una exportación ni acredita que ya exista. `registro_chat.md` es una síntesis '
        'y no sustituye la exportación íntegra. No se han generado respuestas individuales de comprensión.\n')
    write(BASE / 'anexos' / 'README.md', anexo_readme)
    write(BASE / 'CONTENIDO_ENTREGA.md',
        '# Contenido de la carpeta organizada — Taller 5\n\n'
        '**Estado:** Fases 0–5 cerradas; paquete preparado con pendientes de entrega explícitos. '
        'Las respuestas individuales no están incorporadas. El estado del anexo del chat se describe en `anexos/README.md`.\n\n'
        '| Ubicación | Contenido y uso |\n|---|---|\n'
        '| `Taller_5.ipynb` | Informe y código reproducible con salidas, dos gráficos y tres capturas embebidas |\n'
        '| `bi.db` | Modelo estrella SQLite construido y verificado |\n'
        '| `U4_sales_forecasting_train.csv` | Fuente original requerida para repetir el análisis |\n'
        '| `Unidad_5.ipynb` | Cuaderno de apoyo original, conservado sin cambios |\n'
        '| PDF de la actividad y `referencias/` | Instrucciones originales y diapositivas de Módulo 5 |\n'
        '| `README.md`, `requirements.txt` | Descripción, entorno, ejecución local y alternativa Colab |\n'
        '| `salidas/fase_0/` a `salidas/fase_3/` | Tablas, consultas SQL, controles, resúmenes y trayectorias simuladas |\n'
        '| `graficos/` | Dos gráficos finales en PNG |\n'
        '| `evidencias/` | Tres capturas originales de planificación y aprobación, con sus huellas |\n'
        '| `plan_fase_0.md` a `plan_fase_5.md` | Planes, aprobaciones y estados de las fases |\n'
        '| `bitacora.md`, `registro_chat.md` | Supervisión completa y registro de acuerdos, modelo y tiempos |\n'
        '| `pendientes_entrega.md` | Acciones individuales y de publicación todavía no acreditadas |\n'
        '| `_revision/` | Fuentes auxiliares y resultados de revisión; no incluye bibliotecas o cachés |\n'
        '| `anexos/` | Transcripción del chat en Markdown, datos estructurados JSON y explicación de procedencia y corte |\n'
        '| `MANIFIESTO_ENTREGA.json` | Tamaños y SHA-256 para contrastar la copia organizada |\n\n'
        'Se excluyen entornos virtuales, bibliotecas descargadas, cachés de Matplotlib, archivos temporales, '
        'historial `.git`, otras materias y copias recursivas de la entrega. Los gráficos y las capturas se '
        'conservan dentro del notebook y como archivos separados.\n\n'
        'Para Drive, conservar la carpeta organizada y el enlace de lectura informado en el notebook; '
        'la validación y el alcance de acceso se registran según confirme el estudiante. Para GitHub, se conserva '
        'la estructura en `Taller-5/`. El ZIP facilita trasladar el proyecto; no reemplaza la revisión del '
        'notebook o las condiciones de la actividad. El anexo del chat y su corte están documentados en '
        '`anexos/README.md`; cualquier actualización posterior requiere renovar el manifiesto y las copias.\n')


def archivos_fuente():
    root_names = [p.name for p in BASE.iterdir() if p.is_file() and p.suffix.lower() in {'.md', '.ipynb', '.csv', '.pdf', '.db', '.txt'}]
    root_names += ['.gitignore', '.gitattributes']
    files = [BASE / name for name in sorted(set(root_names))]
    for directory in ['salidas', 'graficos', 'evidencias', 'referencias', 'anexos']:
        files += [p for p in (BASE / directory).rglob('*') if p.is_file()]
    files += [p for p in (BASE / '_revision').iterdir() if p.is_file() and p.suffix.lower() in {'.py', '.json', '.png', '.md'}]
    return sorted(set(files), key=lambda p: str(p.relative_to(BASE)))


def sincronizar():
    files = archivos_fuente()
    expected = {str(p.relative_to(BASE)).replace('\\', '/') for p in files}
    for target in [DRIVE, DEST_REPO]:
        target.mkdir(parents=True, exist_ok=True)
        for source in files:
            destination = target / source.relative_to(BASE)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
            assert sha(destination) == sha(source)
        manifest = {
            'taller': 5, 'fecha_utc': datetime.now(timezone.utc).isoformat(),
            'estado': 'Proyecto organizado; pendientes individuales, actualización de versión y entrega según pendientes_entrega.md.',
            'exportacion_chat_incluida': (BASE / 'anexos/chat_taller5.md').is_file() and (BASE / 'anexos/chat_taller5.json').is_file(),
            'criterio': 'Todos los archivos de esta lista; el manifiesto no incluye su propia huella.',
            'archivos': [{'ruta': str(p.relative_to(BASE)).replace('\\', '/'), 'bytes': p.stat().st_size, 'sha256': sha(p)} for p in files],
        }
        notebook_metadata = json.loads((BASE / 'Taller_5.ipynb').read_text(encoding='utf-8'))['metadata']['taller5']
        if 'drive_compartido' in notebook_metadata:
            manifest['drive_compartido'] = notebook_metadata['drive_compartido']
        if manifest['exportacion_chat_incluida']:
            chat = json.loads((BASE / 'anexos/chat_taller5.json').read_text(encoding='utf-8'))
            manifest['exportacion_chat'] = {'corte_utc': chat['fecha_corte_utc'],
                                           'mensajes': chat['completitud']['mensajes'],
                                           'turnos': chat['completitud']['turnos'],
                                           'archivos': ['anexos/chat_taller5.md', 'anexos/chat_taller5.json']}
        write(target / 'MANIFIESTO_ENTREGA.json', json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
        actual = {str(p.relative_to(target)).replace('\\', '/') for p in target.rglob('*') if p.is_file()}
        assert actual == expected | {'MANIFIESTO_ENTREGA.json'}, (str(target), actual - expected)
    # Mismo manifiesto en ambas copias; su fecha de generación también queda idéntica.
    shutil.copyfile(DRIVE / 'MANIFIESTO_ENTREGA.json', DEST_REPO / 'MANIFIESTO_ENTREGA.json')
    zip_path = DRIVE.parent / 'Taller_5_proyecto.zip'
    with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for p in sorted(DRIVE.rglob('*')):
            if p.is_file():
                archive.write(p, str(Path('Taller_5') / p.relative_to(DRIVE)))
    with zipfile.ZipFile(zip_path) as archive:
        assert archive.testzip() is None
        for entry in archive.infolist():
            rel = Path(entry.filename).relative_to('Taller_5')
            assert hashlib.sha256(archive.read(entry)).hexdigest() == sha(DRIVE / rel)
    return {'archivos': len(files) + 1, 'bytes_sin_comprimir': sum(p.stat().st_size for p in DRIVE.rglob('*') if p.is_file()), 'zip_bytes': zip_path.stat().st_size, 'zip_sha256': sha(zip_path)}


def actualizar_readme_repo():
    path = REPO / 'README.md'
    text = path.read_text(encoding='utf-8')
    text = text.replace(
        'Repositorio de trabajos de la materia. La primera aplicación corresponde al\nTaller 6: tableros de control y storytelling con datos de transición energética.',
        'Repositorio de trabajos de la materia. Incluye el Taller 5 de modelado dimensional,\nsimulación y decisión de presupuesto, y el Taller 6 de tableros y storytelling\ncon datos de transición energética.',
    )
    section = '''## Taller 5 — Modelo estrella y presupuesto de combustible

**Informe reproducible:** [Taller_5.ipynb](Taller-5/Taller_5.ipynb). El estudiante comunicó
autorización para entregar este notebook en reemplazo del PDF del informe.
Las Fases 0–5 de preparación están cerradas; las respuestas individuales,
el enlace de Drive, la exportación final del chat y la entrega mantienen su estado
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
ni acceso a la carpeta de Drive. La exportación real del chat se añadirá al final
como anexo complementario.

'''
    if '## Taller 5 — Modelo estrella y presupuesto de combustible' not in text:
        text = text.replace('## Taller 6\n', section + '## Taller 6\n', 1)
    if '- `Taller-5/`:' not in text:
        text = text.replace('## Estructura\n\n', '## Estructura\n\n- `Taller-5/`: informe, datos, base SQLite, resultados, evidencias y documentación del Taller 5.\n', 1)
    text = text.replace('## Ejecutar localmente\n', '## Ejecutar localmente el tablero del Taller 6\n')
    write(path, text)


if __name__ == '__main__':
    assert (REPO / '.git').is_dir(), 'Se requiere una copia actual del repositorio.'
    preparar_fuentes()
    actualizar_documentos()
    actualizar_readme_repo()
    result = sincronizar()
    print(json.dumps(result, ensure_ascii=False))
