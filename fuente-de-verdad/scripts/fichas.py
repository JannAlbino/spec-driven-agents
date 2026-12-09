"""Convierte la Base de Conocimiento de un producto en fichas consultables por ID.

Uso: python fichas.py <carpeta-fuente> <carpeta-salida> [--provisional <carpeta>]
--provisional: respuestas del dueño y decisiones del PO que todavía no están en la fuente oficial
(00-R de un paquete, tablas de respuestas, decisiones D-PO). Solo agrega IDs que la fuente no tiene,
y cada ficha queda marcada «provisional».
Determinista, sin IA: no reescribe ningún texto, solo lo parte, lo etiqueta y lo indexa.
"""
import re, os, sys, json, hashlib, collections, datetime

SRC, OUT = sys.argv[1], sys.argv[2]
PROV = sys.argv[sys.argv.index('--provisional') + 1] if '--provisional' in sys.argv else None
MAX = 60000
IDRE = re.compile(r'\bD-PO-\d+\b|\b(?:Q|EQ|D|DP|PM|ROL|RN|KB|DC|DA|PC)-[0-9A-Za-z]+\b')
MOD_RE = [('connect', r'connect'), ('metria', r'metr[ií]a'), ('rh', r'\brh\b'), ('start', r'\bstart\b'), ('academy', r'academy')]
RES_MOD = {'1': 'transversal', '2': 'transversal', '3': 'connect', '4': 'rh', '5': 'metria', '6': 'start', '7': 'academy', '8': 'asistente-y-cuenta', '9': 'interno'}
PRIO = {'resolucion': 1, 'maestro': 2, 'ficha-producto': 3, 'ficha-negocio': 4}

fichas = []   # dict(id, tipo, titulo, modulo, tema, estado, prioridad, origen, linea, texto)

def leer(n):
    return open(os.path.join(SRC, n), encoding='utf-8').read()

def slug(t):
    t = t.lower()
    for a, b in zip('áéíóúñü·', 'aeiounu-'):
        t = t.replace(a, b)
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t)).strip('-')[:50] or 'general'

def linea(texto, pos):
    return texto.count('\n', 0, pos) + 1

# ---------- 1. Resoluciones del dueño (manda)
def resoluciones(nombre):
    t = leer(nombre)
    secs = [(m.start(), m.group(1)) for m in re.finditer(r'(?m)^## (\d+)\. ', t)]
    def seccion(pos):
        s = None
        for p, n in secs:
            if p <= pos: s = n
        return s
    temas = [(m.start(), m.group(1).strip()) for m in re.finditer(r'(?m)^### (.*)$', t)]
    def tema(pos):
        s = 'General'
        for p, n in temas:
            if p <= pos: s = n
        return s
    heads = list(re.finditer(r'(?m)^#### ((?:Q|EQ|D)-\d+) · _(.*?)_\s*$', t))
    for i, m in enumerate(heads):
        fin = heads[i + 1].start() if i + 1 < len(heads) else len(t)
        sig = re.search(r'(?m)^##{1,2} ', t[m.end():fin])
        if sig: fin = m.end() + sig.start()
        cuerpo = t[m.start():fin].strip()
        fichas.append(dict(id=m.group(1), tipo='resolucion', titulo=tema(m.start()), modulo=RES_MOD.get(seccion(m.start()), 'transversal'),
                           tema=tema(m.start()), estado='Firme', peso=m.group(2), prioridad=PRIO['resolucion'],
                           origen=nombre, linea=linea(t, m.start()), texto=cuerpo))
    # Pendientes (tabla de la sección 1)
    s1 = t[t.find('## 1. '):t.find('## 2. ')]
    for row in re.findall(r'(?m)^\| ((?:Q|EQ|D)-\d+) \| (.*?) \| (.*?) \|$', s1):
        for f in fichas:
            if f['id'] == row[0] and f['origen'] == nombre:
                f['estado'] = 'Pendiente'
                break
        else:
            fichas.append(dict(id=row[0], tipo='resolucion', titulo='Pendientes de decisión', modulo='transversal', tema='Pendientes de decisión',
                               estado='Pendiente', peso='', prioridad=PRIO['resolucion'], origen=nombre, linea=linea(t, t.find(row[0])),
                               texto=f'#### {row[0]} · _Pendiente_\n- **Pregunta:** {row[1]}\n- **Nota:** {row[2]}'))

# ---------- 2. Documento maestro (roles, parámetros, principios)
def maestro(nombre):
    t = leer(nombre)
    secs = list(re.finditer(r'(?m)^## (.*)$', t))
    for i, m in enumerate(secs):
        fin = secs[i + 1].start() if i + 1 < len(secs) else len(t)
        cuerpo = t[m.start():fin].strip()
        num = re.match(r'(\d+)\.', m.group(1))
        sid = f'MAE-{int(num.group(1)):02d}' if num else 'MAE-00'
        fichas.append(dict(id=sid, tipo='maestro', titulo=m.group(1), modulo='transversal', tema=m.group(1), estado='Firme', peso='',
                           prioridad=PRIO['maestro'], origen=nombre, linea=linea(t, m.start()), texto=cuerpo))
        # Filas con ID propio (ROL-xx, PM-xx) también son fichas, apuntando al mismo lugar
        for row in re.finditer(r'(?m)^\| ((?:ROL|PM)-\d+) \|(.*)\|$', cuerpo):
            celdas = [c.strip() for c in row.group(2).split('|')]
            fichas.append(dict(id=row.group(1), tipo='maestro-fila', titulo=celdas[0], modulo='transversal', tema=m.group(1),
                               estado=next((c for c in celdas if c in ('Firme', 'Por confirmar', 'Pendiente', 'Propuesta')), 'Firme'),
                               peso='', prioridad=PRIO['maestro'], origen=nombre, linea=linea(t, m.start() + row.start()),
                               texto=row.group(0), dentro_de=sid))

# ---------- 3. Anexos de fichas KB
def anexo(nombre, tipo):
    t = leer(nombre)
    heads = list(re.finditer(r'(?m)^(#{2,6}) (.*?) · (KB-[0-9a-f]{8})\s*\n_Ruta: (.*?)_', t))
    for i, m in enumerate(heads):
        fin = heads[i + 1].start() if i + 1 < len(heads) else len(t)
        cuerpo = t[m.start():fin].strip()
        # Tablas que la exportación dejó como «# encabezado»: se bajan a texto para no romper la jerarquía
        cuerpo = re.sub(r'(?m)^# (?=\S)', '', cuerpo)
        ruta = m.group(4)
        meta = dict(re.findall(r'(tipo|producto): ([^·]+?)\s*(?:·|$)', ruta))
        camino = ruta.split(' · ')[0].split(' › ')
        mod = meta.get('producto', '').strip()
        mod = {'metría': 'metria'}.get(mod, mod)
        if not mod:
            for nom, rx in MOD_RE:
                if any(re.search(rx, s, re.I) for s in camino[1:3]):
                    mod = nom; break
        if not mod:
            mod = 'transversal' if tipo == 'ficha-producto' else 'negocio'
        tema = camino[1] if len(camino) > 1 else 'General'
        if len(camino) > 2 and mod != 'transversal':
            tema = camino[2] if not re.search(r'involve·', camino[1]) else (camino[2] if len(camino) > 2 else camino[1])
        alias = []
        if 'También lo preguntan así' in cuerpo:
            alias = [l.strip() for l in cuerpo.split('También lo preguntan así', 1)[1].splitlines() if l.strip()][:8]
        fichas.append(dict(id=m.group(3), tipo=tipo, titulo=m.group(2), modulo=mod, tema=tema, estado='Validada',
                           peso=meta.get('tipo', '').strip(), prioridad=PRIO[tipo], origen=nombre, linea=linea(t, m.start()),
                           texto=cuerpo, alias=alias, ruta=' › '.join(camino)))

archivos = sorted(os.listdir(SRC))
for n in archivos:
    if n.startswith('00-RESOLUCIONES'): resoluciones(n)
for n in archivos:
    if n.startswith('00-CONOCIMIENTO'): maestro(n)
for n in archivos:
    if n.startswith('00a-'): anexo(n, 'ficha-producto')
    if n.startswith('00b-'): anexo(n, 'ficha-negocio')

# ---------- 4. Fuente provisional (respuestas del dueño fuera de Drive)
FLUJO = {'general': 'transversal', 'connect': 'connect', 'rh': 'rh', 'metría': 'metria', 'metria': 'metria', 'start': 'start',
         'academy': 'academy', 'agente y cuenta': 'asistente-y-cuenta', 'interno': 'interno'}
def modulo_por_texto(t):
    for nom, rx in MOD_RE:
        if re.search(rx, t, re.I): return nom
    if re.search(r'agente|cuenta|involve®|conversaci', t, re.I): return 'asistente-y-cuenta'
    return 'transversal'
def provisional(carpeta):
    ya = {f['id'] for f in fichas}
    flujo = {}
    for n in sorted(os.listdir(carpeta)):
        t = open(os.path.join(carpeta, n), encoding='utf-8').read()
        for row in re.findall(r'(?m)^\| ((?:Q|EQ|D|PC)-\d+) \| ([^|]+) \|', t):
            flujo[row[0]] = FLUJO.get(row[1].strip().lower(), 'transversal')
    def agrega(fid, tema, mod, peso, nombre, t, pos, cuerpo):
        fichas.append(dict(id=fid, tipo='resolucion', titulo=tema, modulo=mod, tema=tema, estado='Firme · provisional (no está en Drive)',
                           peso=peso, prioridad=PRIO['resolucion'], origen=f'provisional/{nombre}', linea=linea(t, pos), texto=cuerpo))
        ya.add(fid)
    for n in sorted(os.listdir(carpeta)):
        if not n.endswith('.md') or n == 'LEEME.md': continue
        t = open(os.path.join(carpeta, n), encoding='utf-8').read()
        # Resoluciones con encabezado «### Q-192 · tema · peso»
        hs = list(re.finditer(r'(?m)^#{3,4} ((?:Q|EQ|D|PC)-\d+) · (.*?)(?: · (.*))?$', t))
        for i, m in enumerate(hs):
            fin = hs[i + 1].start() if i + 1 < len(hs) else len(t)
            sig = re.search(r'(?m)^##? ', t[m.end():fin])
            if sig: fin = m.end() + sig.start()
            tema = m.group(2).strip()
            if m.group(1) in ya:
                # Pendiente en la fuente oficial pero ya resuelta aquí: manda la resolución, marcada provisional
                previa = next((f for f in fichas if f['id'] == m.group(1)), None)
                sigue_pendiente = 'Pendiente' in (m.group(3) or '') or re.search(r'(?i)queda pendiente|se mantiene pendiente', t[m.start():fin])
                if previa and previa['estado'] == 'Pendiente' and not sigue_pendiente:
                    previa.update(texto=t[m.start():fin].strip() + f"\n- **En la fuente oficial:** sigue como pendiente (`{previa['origen']}` línea {previa['linea']}).",
                                  estado='Firme · provisional (en Drive sigue pendiente)', origen=f'provisional/{n}', linea=linea(t, m.start()))
                continue
            agrega(m.group(1), tema, flujo.get(m.group(1)) or modulo_por_texto(tema), (m.group(3) or '').strip(), n, t, m.start(), t[m.start():fin].strip())
        # Filas de respuestas que no tienen encabezado propio (PC-xxx)
        for m in re.finditer(r'(?m)^\| ((?:Q|EQ|D|PC)-\d+) \| ([^|]+) \|(.*)\|$', t):
            if m.group(1) in ya: continue
            celdas = [c.strip() for c in m.group(3).split('|')]
            cuerpo = f"### {m.group(1)} · {m.group(2).strip()}\n- **Opción:** {celdas[0] if celdas else ''}\n- **Decisión:** {celdas[1] if len(celdas) > 1 else ''}" + \
                     (f"\n- **Literal:** {celdas[2]}" if len(celdas) > 2 and celdas[2] else '') + (f"\n- **Qué cambia:** {celdas[3]}" if len(celdas) > 3 else '')
            agrega(m.group(1), 'Respuestas ronda 1.3.0 · ' + m.group(2).strip(), FLUJO.get(m.group(2).strip().lower(), 'transversal'), '', n, t, m.start(), cuerpo)
        # Decisiones del PO
        dpo = list(re.finditer(r'(?m)^### (D-PO-\d+) · (.*)$', t))
        for i, m in enumerate(dpo):
            fin = dpo[i + 1].start() if i + 1 < len(dpo) else len(t)
            agrega(m.group(1), 'Decisiones del PO · ' + m.group(2).strip(), modulo_por_texto(m.group(2) + t[m.end():fin][:400]), '', n, t, m.start(), t[m.start():fin].strip())
        m = re.match(r'# (.*\((D-PO-\d+)\).*)$', t, re.M)
        if m and m.group(2) not in ya:
            agrega(m.group(2), 'Decisiones del PO · ' + m.group(1), modulo_por_texto(m.group(1)), '', n, t, 0, '### ' + m.group(2) + ' · ' + m.group(1) + '\n' + t.split('\n', 1)[1])
if PROV:
    provisional(PROV)

# ---------- citas (aristas del grafo) y quién cita a quién
ids = {f['id'] for f in fichas}
for f in fichas:
    f['cita'] = sorted({x for x in IDRE.findall(f['texto']) if x != f['id']})
citado = collections.defaultdict(set)
for f in fichas:
    for x in f['cita']:
        citado[x].add(f['id'])
for f in fichas:
    f['citada_por'] = sorted(citado.get(f['id'], ()))
    # Una ficha de menor prioridad que una resolución cita queda marcada: al consultarla se ve qué la corrige
    f['corregida_por'] = sorted(x for x in f['citada_por'] if x.split('-')[0] in ('Q', 'EQ', 'D') and f['tipo'] != 'resolucion')

# ---------- escribir archivos por módulo y tema, cada uno ≤ MAX caracteres
def carpeta(f):
    if f['modulo'] in ('transversal',): return 'transversal'
    if f['modulo'] == 'negocio': return 'negocio'
    return f'modulos/{f["modulo"]}'
ORDEN_TIPO = {'resolucion': 1, 'maestro': 2, 'maestro-fila': 2, 'ficha-producto': 3, 'ficha-negocio': 4}
NOMBRE_TIPO = {'resolucion': '1-resoluciones', 'maestro': '2-maestro', 'ficha-producto': '3-fichas', 'ficha-negocio': '4-negocio'}
grupos = collections.defaultdict(list)
for f in fichas:
    if f['tipo'] == 'maestro-fila':
        continue
    grupos[(carpeta(f), NOMBRE_TIPO[f['tipo']])].append(f)

def ficha_md(f):
    meta = [f"**{f['id']}** · {f['tipo']} · prioridad {f['prioridad']} · estado: {f['estado']}" + (f" · {f['peso']}" if f['peso'] else ''),
            f"tema: {f['tema']} · origen: `{f['origen']}` línea {f['linea']}"]
    if f['cita']: meta.append('cita: ' + ', '.join(f['cita'][:25]))
    if f['corregida_por']: meta.append('**corregida por: ' + ', '.join(f['corregida_por']) + '** (manda la resolución)')
    lineas = f['texto'].split('\n')
    titulo = re.sub(r'^#{2,6} ', '', lineas[0])
    resto = '\n'.join(re.sub(r'^#{1,6} ', '##### ', l) for l in lineas[1:])
    return f"<a id=\"{f['id']}\"></a>\n### {titulo}\n> " + '  \n> '.join(meta) + '\n' + resto + '\n'
indice = {}
archivos_out = []
for (carp, tipo), fs in sorted(grupos.items()):
    fs.sort(key=lambda f: (f['origen'], f['linea']))
    partes, actual, tam = [], [], 0
    for f in fs:
        md = ficha_md(f)
        if actual and tam + len(md) > MAX:
            partes.append(actual); actual, tam = [], 0
        actual.append((f, md)); tam += len(md)
    partes.append(actual)
    for n, parte in enumerate(partes, 1):
        nombre = tipo + (f"-{n:02d}" if len(partes) > 1 else '') + '.md'
        rel = f"{carp}/{nombre}"
        temas = list(dict.fromkeys(f['tema'] for f, _ in parte))
        toc = '\n'.join(f"- {t}: " + ', '.join(f['id'] for f, _ in parte if f['tema'] == t) for t in temas)
        enc = f"# {carp} · {tipo}" + (f" ({n} de {len(partes)})" if len(partes) > 1 else '') + "\n\n> Generado por `scripts/fichas.py` desde la Base de Conocimiento. No editar a mano: se regenera.\n> Jerarquía: resoluciones del dueño (1) > documento maestro (2) > fichas de producto (3) > fichas de negocio (4) > prototipo.\n\n## Contenido\n" + toc + "\n\n## Fichas\n\n"
        os.makedirs(os.path.join(OUT, carp), exist_ok=True)
        open(os.path.join(OUT, rel), 'w', encoding='utf-8').write(enc + '\n'.join(md for _, md in parte))
        archivos_out.append((rel, len(parte), sum(len(m) for _, m in parte)))
        for f, _ in parte:
            indice[f['id']] = dict(archivo=rel, ancla=f['id'], tipo=f['tipo'], modulo=f['modulo'], tema=f['tema'], titulo=f['titulo'][:120],
                                   estado=f['estado'], prioridad=f['prioridad'], origen=f"{f['origen']}:{f['linea']}",
                                   cita=f['cita'], citada_por=f['citada_por'], corregida_por=f['corregida_por'])
for f in fichas:
    if f['tipo'] == 'maestro-fila':
        padre = indice[f['dentro_de']]
        indice[f['id']] = dict(archivo=padre['archivo'], ancla=f['dentro_de'], tipo='maestro', modulo='transversal', tema=f['tema'], titulo=f['titulo'],
                               estado=f['estado'], prioridad=2, origen=f"{f['origen']}:{f['linea']}", cita=f['cita'],
                               citada_por=f['citada_por'], corregida_por=f['corregida_por'], texto=f['texto'])

# ---------- alias: término → ids (títulos del glosario y «También lo preguntan así»)
alias = collections.defaultdict(set)
for f in fichas:
    if f['tipo'].startswith('ficha'):
        if f.get('peso') in ('termino', 'glosario') or 'Glosario' in f.get('ruta', ''):
            alias[f['titulo'].lower().strip()].add(f['id'])
        for a in f.get('alias', []):
            alias[a.lower().strip(' ¿?')].add(f['id'])
    if f['tipo'] == 'maestro-fila':
        alias[f['titulo'].lower()].add(f['id'])

json.dump(indice, open(os.path.join(OUT, 'indice.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({k: sorted(v) for k, v in sorted(alias.items())}, open(os.path.join(OUT, 'alias.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- _version.md e _indice.md
ver = ['# Versión de la fuente\n', f'Generado: {datetime.date.today().isoformat()} con `scripts/fichas.py`.\n', '| Archivo fuente | Bytes | sha256 |', '| --- | --- | --- |']
for n in archivos:
    if n.endswith('.md') and n.startswith('00'):
        b = open(os.path.join(SRC, n), 'rb').read()
        ver.append(f'| `{n}` | {len(b)} | `{hashlib.sha256(b).hexdigest()[:16]}…` |')
if PROV:
    ver += ['', f'Fuente provisional (`{PROV}`): respuestas del dueño que no están en la fuente oficial.', '', '| Archivo | Bytes | sha256 |', '| --- | --- | --- |']
    for n in sorted(os.listdir(PROV)):
        if n.endswith('.md') and n != 'LEEME.md':
            b = open(os.path.join(PROV, n), 'rb').read()
            ver.append(f'| `{n}` | {len(b)} | `{hashlib.sha256(b).hexdigest()[:16]}…` |')
open(os.path.join(OUT, '_version.md'), 'w', encoding='utf-8').write('\n'.join(ver) + '\n')

cnt = collections.Counter((carpeta(f), f['tipo']) for f in fichas if f['tipo'] != 'maestro-fila')
pend = sorted(f['id'] for f in fichas if f['estado'] == 'Pendiente')
prov = sum(1 for f in fichas if 'provisional' in f['estado'])
corr = sum(1 for v in indice.values() if v['corregida_por'])
L = ['# Fuente de verdad consultable\n',
     'Cada hecho es una ficha con su ID, su origen (archivo y línea) y su prioridad. Se consulta por ID o por término con `scripts/consultar.py`; nadie lee la fuente completa.\n',
     '| Carpeta | Resoluciones | Maestro | Fichas producto | Fichas negocio |', '| --- | --- | --- | --- | --- |']
for c in sorted({k[0] for k in cnt}):
    L.append(f"| `{c}/` | {cnt[(c,'resolucion')]} | {cnt[(c,'maestro')]} | {cnt[(c,'ficha-producto')]} | {cnt[(c,'ficha-negocio')]} |")
L += ['', f'IDs en el índice: {len(indice)} · términos en `alias.json`: {len(alias)} · fichas con «corregida por» una resolución: {corr} · **provisionales (no están en Drive): {prov}**', '',
      f'Pendientes del dueño: {", ".join(pend)}', '', '## Archivos', '', '| Archivo | Fichas | Caracteres |', '| --- | --- | --- |']
L += [f'| `{r}` | {n} | {c:,} |' for r, n, c in archivos_out]
open(os.path.join(OUT, '_indice.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(json.dumps(dict(fichas=len(fichas), indice=len(indice), alias=len(alias), archivos=len(archivos_out), max=max(c for *_, c in archivos_out), corregidas=corr, pendientes=pend), ensure_ascii=False))
