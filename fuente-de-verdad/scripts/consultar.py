"""Consulta la fuente de verdad consultable sin leerla completa.

  python consultar.py <fuente> id Q-040 PM-05          -> las fichas, con lo que las corrige y lo que citan
  python consultar.py <fuente> buscar "crédito de vacante"   -> IDs por término (alias.json) y por título
  python consultar.py <fuente> contexto <spec> [--modulo connect]   (sin --modulo: se toma de modulos/<m>/ en la ruta, o transversal) [--salida contexto.md] [--max 120000]
        -> arma el paquete de contexto para revisar esa spec contra la fuente:
           base transversal + resoluciones del módulo + fichas que la spec cita o nombra,
           y una tabla de trazas (ID que cita la spec -> existe / pendiente / no está en la fuente).
"""
import re, os, sys, json, unicodedata

IDRE = re.compile(r'\bD-PO-\d+\b|\b(?:Q|EQ|D|DP|PM|ROL|KB|PC)-[0-9A-Za-z]+\b')

def norm(t):
    t = unicodedata.normalize('NFD', t.lower())
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn')

class Fuente:
    def __init__(self, raiz):
        self.raiz = raiz
        self.ix = json.load(open(os.path.join(raiz, 'indice.json'), encoding='utf-8'))
        self.alias = json.load(open(os.path.join(raiz, 'alias.json'), encoding='utf-8'))
        self._cache = {}

    def texto(self, fid):
        e = self.ix[fid]
        if 'texto' in e:  # fila de tabla (ROL, PM)
            return f'<a id="{fid}"></a>\n### {fid} · {e["titulo"]}\n> maestro · prioridad 2 · origen `{e["origen"]}`\n\n{e["texto"]}\n'
        if e['archivo'] not in self._cache:
            self._cache[e['archivo']] = open(os.path.join(self.raiz, e['archivo']), encoding='utf-8').read()
        t = self._cache[e['archivo']]
        i = t.find(f'<a id="{e["ancla"]}"></a>')
        j = t.find('<a id="', i + 5)
        return t[i: j if j > 0 else len(t)].strip() + '\n'

    def con_correcciones(self, fids):
        """Cada ficha llega con las resoluciones que la corrigen: así no se lee un valor viejo sin su corrección."""
        out = []
        for f in fids:
            if f in self.ix and f not in out:
                out.append(f)
                out += [c for c in self.ix[f]['corregida_por'] if c not in out]
        return out

    def buscar(self, termino):
        n = norm(termino)
        hits = set()
        for k, v in self.alias.items():
            if n in norm(k):
                hits.update(v)
        for k, e in self.ix.items():
            if n in norm(e['titulo']) or n in norm(e['tema']):
                hits.add(k)
        return sorted(hits, key=lambda k: (self.ix[k]['prioridad'], k))

def leer_spec(ruta):
    if os.path.isdir(ruta):
        partes = []
        for d, subs, fs in os.walk(ruta):
            subs.sort()
            partes += [open(os.path.join(d, f), encoding='utf-8').read() for f in sorted(fs) if f.endswith('.md')]
        return '\n'.join(partes)
    return open(ruta, encoding='utf-8').read()

def contexto(F, spec, modulo, maximo):
    t = leer_spec(spec)
    citados = sorted(set(IDRE.findall(t)))
    trazas = []
    for c in citados:
        if c in F.ix:
            e = F.ix[c]
            est = 'Pendiente del dueño' if e['estado'] == 'Pendiente' else ('Existe · provisional' if 'provisional' in e['estado'] else 'Existe')
            trazas.append((c, est, e['archivo'], ', '.join(e['corregida_por'])))
        elif c.split('-')[0] in ('Q', 'EQ', 'D', 'PM', 'ROL', 'KB', 'PC'):
            trazas.append((c, 'No está en la fuente', '—', ''))
    # Términos de la fuente que la spec nombra (glosario y preguntas frecuentes), solo de 6+ letras para evitar ruido
    nt = norm(t)
    nombrados = set()
    for k, v in F.alias.items():
        if len(k) >= 6 and norm(k) in nt:
            nombrados.update(x for x in v if F.ix[x]['modulo'] in ('transversal', modulo))
    base = [k for k, e in F.ix.items() if e['tipo'] == 'maestro' and 'texto' not in e]
    pend = [k for k, e in F.ix.items() if e['estado'] == 'Pendiente']
    del_modulo = [k for k, e in F.ix.items() if e['modulo'] == modulo and e['tipo'] == 'resolucion']
    generales = [k for k, e in F.ix.items() if e['modulo'] == 'transversal' and e['tipo'] == 'resolucion']
    cit = [c for c, est, *_ in trazas if est != 'No está en la fuente']
    orden = [('Base: documento maestro (roles, parámetros, reglas)', base),
             ('Pendientes del dueño', pend),
             (f'Resoluciones del módulo {modulo}', del_modulo),
             ('Lo que la spec cita por ID (con lo que lo corrige)', F.con_correcciones(cit)),
             ('Resoluciones generales', generales),
             ('Términos que la spec nombra', F.con_correcciones(sorted(nombrados)))]
    vistos, bloques, tam, fuera = set(), [], 0, []
    for titulo, ids in orden:
        partes = []
        for k in ids:
            if k in vistos: continue
            tx = F.texto(k)
            if tam + len(tx) > maximo:
                fuera.append(k); continue
            vistos.add(k); partes.append(tx); tam += len(tx)
        if partes:
            bloques.append(f'## {titulo}\n\n' + '\n'.join(partes))
    cab = [f'# Contexto de la fuente para revisar `{os.path.basename(spec.rstrip("/"))}` · módulo {modulo}\n',
           'Jerarquía: resoluciones del dueño (1) > documento maestro (2) > fichas (3-4) > prototipo. Si una ficha trae «corregida por», manda la resolución.',
           f'Fichas incluidas: {len(vistos)} · {tam:,} caracteres' + (f' · **quedaron fuera por tamaño: {len(fuera)}** (consúltalas con `consultar.py id`)' if fuera else ''), '',
           '## Trazas: IDs que cita la spec', '', '| ID | Estado en la fuente | Dónde | Corregida por |', '| --- | --- | --- | --- |']
    cab += [f'| {a} | {b} | `{c}` | {d} |' for a, b, c, d in trazas] or ['| — | La spec no cita IDs de la fuente | | |']
    return '\n'.join(cab) + '\n\n' + '\n'.join(bloques), trazas, fuera

if __name__ == '__main__':
    a = sys.argv[1:]
    F = Fuente(a[0]); cmd = a[1]
    if cmd == 'id':
        for k in F.con_correcciones(a[2:]):
            print(F.texto(k))
        faltan = [x for x in a[2:] if x not in F.ix]
        if faltan: print('No están en la fuente:', ', '.join(faltan))
    elif cmd == 'buscar':
        for k in F.buscar(' '.join(a[2:]))[:40]:
            e = F.ix[k]; print(f"{k:12} p{e['prioridad']} {e['modulo']:20} {e['titulo'][:70]}  ({e['archivo']})")
    elif cmd == 'contexto':
        m = re.search(r'modulos[/\\]([^/\\]+)', os.path.abspath(a[2]))
        mod = a[a.index('--modulo') + 1] if '--modulo' in a else (m.group(1) if m else 'transversal')
        mx = int(a[a.index('--max') + 1]) if '--max' in a else 120000
        sal = a[a.index('--salida') + 1] if '--salida' in a else None
        md, tr, fuera = contexto(F, a[2], mod, mx)
        if sal: open(sal, 'w', encoding='utf-8').write(md)
        from collections import Counter
        print(dict(Counter(x[1] for x in tr)), 'caracteres', len(md), 'fuera', len(fuera))
