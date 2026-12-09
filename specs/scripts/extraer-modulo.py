"""Saca de un paquete de specs grande solo lo que toca a un módulo o flujo, para dárselo al redactor.

  python extraer-modulo.py <paquete.zip | carpeta-spec> <salida> --semillas H-01,H-02 [--pantallas P-01] --palabras "palabra 1,palabra 2"
         [--familias RN,CT,CP] [--archivos-pantalla "1.1,1.2,6.10"] [--fuera "00-kit,ingenieria"] [--extra <archivo>...]

Sirve para cualquier producto; lo propio de cada paquete va en las opciones (LEEME-producto.md dice cuáles usar):
--familias           prefijos de reglas, contratos y casos que se agregan cuando las historias los citan
--archivos-pantalla  inicio del nombre de los archivos donde cuentan las --pantallas (vacío: en todos)
--fuera              carpetas del zip que no son spec

Acepta el zip del paquete tal como sale, o la carpeta descomprimida. Recorre las subcarpetas de la spec
(0-ingesta … 6-contratos-y-sistema) y deja fuera el kit (00-kit-*). Si el paquete trae pruebas de
aceptación en Gherkin (ingenieria/aceptacion/*.feature), las agrega solas.

Sin IA. Por cada archivo de la spec copia, con su número de línea:
- las líneas que citan una semilla o una palabra clave,
- las que definen (inician fila o encabezado con) los IDs de --familias que citan las líneas de las semillas,
- el encabezado de sección y el de la tabla de cada línea, para que se entienda.
Nada se resume ni se reescribe.
"""
import os, re, sys, collections
spec, out = sys.argv[1], sys.argv[2]
arg = lambda k, d='': sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
semillas = [s.strip() for s in arg('--semillas').split(',') if s.strip()]
palabras = [p.strip().lower() for p in arg('--palabras').split(',') if p.strip()]
extras = [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == '--extra']
# --pantallas INV-P-22,INV-P-28: semillas que solo cuentan en los archivos de pantallas (1.1, 1.2, 6.10),
# porque una pantalla la comparten muchas historias y en el resto de la spec arrastraría todo
pantallas = [s.strip() for s in arg('--pantallas').split(',') if s.strip()]
_ap = [x.strip() for x in arg('--archivos-pantalla', '1.1,1.2,6.10').split(',') if x.strip()]
ARCH_PANTALLA = re.compile(r'^(' + '|'.join(re.escape(x) + '-' for x in _ap) + ')') if _ap else re.compile('')
FAMILIAS = [f.strip() for f in arg('--familias', 'RN,CT,CP').split(',') if f.strip()]
FAM = re.compile(r'\b(?:' + '|'.join(re.escape(f) for f in FAMILIAS) + r')-\d+\b')  # reglas, contratos y casos de prueba
LISTA = 40  # una línea que cita más IDs que esto es un inventario: se copia, pero no se expande desde ella
if spec.lower().endswith('.zip'):
    import zipfile, tempfile
    tmp = tempfile.mkdtemp(prefix='paquete-')
    zipfile.ZipFile(spec).extractall(tmp)
    spec = tmp
_fu = [x.strip() for x in arg('--fuera', '00-kit,ingenieria').split(',') if x.strip()]
FUERA = re.compile(r'^(' + '|'.join(re.escape(x) for x in _fu + ['__MACOSX']) + r'|\.)', re.I)
archivos = []
for d, subs, fs in os.walk(spec):
    subs[:] = sorted(x for x in subs if not FUERA.match(x))
    archivos += [os.path.join(d, f) for f in sorted(fs) if f.endswith('.md') and not f.startswith(('LEEME', 'README', '_', '.'))]
for d, subs, fs in os.walk(spec):
    if os.path.basename(d) == 'aceptacion' and 'ingenieria' in d.replace(os.sep, '/'):
        extras += [os.path.join(d, f) for f in sorted(fs) if f.endswith('.feature') and not f.startswith('.')
                   and os.path.join(d, f) not in extras and '__MACOSX' not in d]
archivos = sorted(archivos, key=os.path.basename) + extras
if not archivos:
    sys.exit('No encontré subsecciones .md en ' + spec)
textos = {a: open(a, encoding='utf-8').read().split('\n') for a in archivos}

def es_hit(l, ids):
    ll = l.lower()
    return any(re.search(r'\b' + re.escape(i) + r'\b', l) for i in ids) or any(p in ll for p in palabras)

# 1. líneas semilla y 2. IDs que citan (una vuelta de expansión)
ids = set(semillas)
hits = {a: {n for n, l in enumerate(ls) if es_hit(l, ids) or (ARCH_PANTALLA.match(os.path.basename(a)) and
                                                        any(re.search(r'\b' + re.escape(i) + r'\b', l) for i in pantallas))}
        for a, ls in textos.items()}
por_semilla = lambda l: any(re.search(r'\b' + re.escape(i) + r'\b', l) for i in semillas)
citados = collections.Counter(x for a, ns in hits.items() for n in ns
                              if por_semilla(textos[a][n]) and len(set(re.findall(r'\b[A-Z]{2,4}(?:-[A-Z])?-\d+\b', textos[a][n]))) <= LISTA
                              for x in FAM.findall(textos[a][n]))
nuevos = {x for x, c in citados.items() if x not in ids}
defin = re.compile(r'^\s*(?:\|\s*|#{1,6}\s*)(' + '|'.join(re.escape(x) for x in sorted(nuevos)) + r')\b') if nuevos else None
for a, ls in textos.items():
    for n, l in enumerate(ls):
        if defin and defin.match(l):
            hits[a].add(n)

os.makedirs(out, exist_ok=True)
inv = ['# Extracto del módulo\n', f'Semillas: {", ".join(semillas)} · pantallas: {", ".join(pantallas)} · palabras: {", ".join(palabras)} · IDs agregados por cita: {len(nuevos)}', '',
       'Cada archivo trae solo las líneas que tocan el módulo, con su número de línea en el original. Lo que no está aquí no se revisó para este módulo.', '',
       '| Archivo de la spec | Líneas copiadas | Caracteres |', '| --- | --- | --- |']
total = 0
for a, ls in textos.items():
    ns = sorted(hits[a])
    if not ns: continue
    ctx = set(ns)
    for n in ns:
        for k in range(n, -1, -1):                       # encabezado de sección
            if ls[k].startswith('#'): ctx.add(k); break
        if ls[n].lstrip().startswith('|'):               # encabezado de tabla (las 2 primeras filas)
            k = n
            while k > 0 and ls[k - 1].lstrip().startswith('|'): k -= 1
            ctx.update({k, k + 1})
    cuerpo, prev = [], -2
    for n in sorted(ctx):
        if n != prev + 1: cuerpo.append('')
        cuerpo.append(f'{ls[n]}' if ls[n].startswith('#') else ls[n])
        prev = n
    nombre = os.path.basename(a)
    txt = f'<!-- Extracto de {nombre}: {len(ns)} líneas del módulo, con encabezados de contexto. Original: {len(ls)} líneas. -->\n' + '\n'.join(cuerpo) + '\n'
    open(os.path.join(out, nombre), 'w', encoding='utf-8').write(txt)
    inv.append(f'| `{nombre}` | {len(ns)} | {len(txt):,} |'); total += len(txt)
inv += ['', f'Total: {total:,} caracteres.']
open(os.path.join(out, '_inventario.md'), 'w', encoding='utf-8').write('\n'.join(inv) + '\n')
print(len(nuevos), total)
