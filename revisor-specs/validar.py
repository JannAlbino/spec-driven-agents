#!/usr/bin/env python3
"""Validador de specs sin IA (paso 1 del juez del revisor de specs).

Uso:
  python validar.py spec-<proyecto>-v<n>.md            -> revisa el markdown
  python validar.py spec-<proyecto>/                    -> spec partida (GUIA-FORMATO.md): _indice + todos los .md
  python validar.py spec-<producto>/ --modulo vacantes  -> producto con módulos: _indice + transversal/ + modulos/vacantes/
  python validar.py spec.json --schema spec.schema.json -> valida JSON contra el schema

Imprime hallazgos H-V-NN con el formato común y termina con código 1 si hay
Bloqueantes. No usa IA: solo estructura, IDs y reglas de llenado.
"""
import os, re, sys, json

CASOS = ["Sin registros", "Información incompleta o inválida", "Ya lo atendió otra persona",
         "Sin permiso", "Fuera de límites", "Doble envío o reintento", "Lo de otra persona o empresa",
         "Un sistema externo no responde", "Falla a medias en varios pasos", "Pasa algo automático sin usuario"]
TIPOS = {"validación", "sin permiso", "no existe", "conflicto", "regla de negocio", "no disponible", "ninguna", "—", "-", ""}
SECCIONES = ["## 1. Producto", "## 2. Glosario", "## 3. Actores", "## 4. Información que se maneja",
             "## 5. Reglas de negocio", "## 6. Flujos", "## 7. Calidad", "## 8. Referencias",
             "## Supuestos", "## Preguntas abiertas", "## Decisiones", "## Checklist"]
YAML = ["proyecto", "version", "estado", "responsable", "fecha", "rondasConPO"]
POR_DEFINIR_OK = re.compile(r"Por definir:\s*[^()]+\(\d{4}-\d{2}-\d{2}\)", re.I)

hall = []
def H(sev, ubic, evid, preg="", comp="estructura"):
    hall.append(dict(id=f"H-V-{len(hall)+1:02d}", especialista="validador", comprobacion=comp,
                     severidad=sev, ubicacion=ubic, evidencia=evid, pregunta=preg))

def rows(block):
    """Filas de tablas markdown (sin encabezado ni separador)."""
    out, lines = [], block.splitlines()
    for i, l in enumerate(lines):
        if l.strip().startswith("|") and not re.match(r"^\|\s*-{3}", l.strip()):
            prev = lines[i-1].strip() if i else ""
            nxt = lines[i+1].strip() if i+1 < len(lines) else ""
            if re.match(r"^\|\s*-{3}", nxt):  # es encabezado
                continue
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            out.append(cells)
    return out

def sections(text, start, stop_level="## "):
    """Todas las apariciones de una sección (en una spec partida puede estar en transversal y en el módulo)."""
    out, i = [], text.find(start)
    while i >= 0:
        j = text.find("\n" + stop_level, i + len(start))
        out.append(text[i: j if j > 0 else len(text)])
        i = text.find(start, i + len(start))
    return "\n".join(out)

def section(text, start, stop_level="## "):
    i = text.find(start)
    if i < 0: return ""
    j = text.find("\n" + stop_level, i + len(start))
    return text[i: j if j > 0 else len(text)]

def leer_spec(path, modulo=None):
    """Texto de la spec. Si es carpeta (spec partida), une _indice.md primero y luego los .md en orden de ruta."""
    if not os.path.isdir(path):
        return open(path, encoding="utf-8").read()
    raiz = os.path.abspath(path)
    carpetas = [raiz]
    if modulo:
        carpetas = [os.path.join(raiz, "transversal"), os.path.join(raiz, "modulos", modulo)]
        if not os.path.isdir(carpetas[1]):
            sys.exit(f"No existe el módulo «{modulo}» en {path}/modulos/.")
    elif os.path.isdir(os.path.join(raiz, "modulos")):
        mods = sorted(os.listdir(os.path.join(raiz, "modulos")))
        sys.exit("La spec tiene varios módulos: valida uno a la vez con --modulo <nombre>. Módulos: " + ", ".join(mods))
    partes = []
    ind = os.path.join(raiz, "_indice.md")
    if os.path.exists(ind):
        partes.append(open(ind, encoding="utf-8").read())
    encontrados = []
    for n, c in enumerate(carpetas):
        if not os.path.isdir(c):
            continue
        for d, subs, fs in os.walk(c):
            if not modulo and os.path.abspath(d) == raiz:
                subs[:] = [x for x in subs if x != "modulos"]
            for f in fs:
                if f.endswith(".md") and f not in ("_indice.md", "_version.md", "README.md", "LEEME.md"):
                    rel = os.path.relpath(os.path.join(d, f), c).replace(os.sep, "/")
                    num = rel.split("/")[0][:2]
                    # Orden de la plantilla: el número del archivo o carpeta manda sobre la carpeta (transversal o módulo)
                    encontrados.append(((num if num.isdigit() else "89"), n, rel, os.path.join(d, f)))
    for *_, ruta in sorted(encontrados):
        partes.append(open(ruta, encoding="utf-8").read())
    return "\n\n".join(partes)

def validar_md(path, modulo=None):
    t = leer_spec(path, modulo)
    # YAML
    m = re.match(r"^---\n(.*?)\n---", t, re.S)
    if not m:
        H("Bloqueante", "Encabezado YAML", "No hay encabezado YAML al inicio.")
        meta = {}
    else:
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        for k in YAML:
            if k not in meta or not meta[k].strip():
                H("Importante", "Encabezado YAML", f"Falta «{k}».")
        if meta.get("estado") not in ("borrador", "en-revision", "aprobada"):
            H("Menor", "Encabezado YAML", f"estado «{meta.get('estado')}» no es borrador, en-revision ni aprobada.")
        try:
            if int(meta.get("rondasConPO", 0)) > 3:
                H("Bloqueante", "Encabezado YAML", f"rondasConPO = {meta['rondasConPO']}; el máximo es 3.",
                  "¿Se convoca la junta de cierre para decidir qué entra a esta versión?")
        except ValueError:
            H("Menor", "Encabezado YAML", "rondasConPO no es un número.")
    # Secciones
    pos = -1
    for s in SECCIONES:
        p = t.find(s)
        if p < 0:
            H("Bloqueante", s.strip("# "), "Falta la sección o cambió su título.")
        elif p < pos:
            H("Menor", s.strip("# "), "La sección está fuera de orden.")
        pos = max(pos, p)
    # Placeholders
    for n, l in enumerate(t.splitlines(), 1):
        if re.search(r"\[\s*\]|\[(nombre|A0X|E0X|F0X|R0X|Qué pasa|Lo que ve el usuario)[^\]]*\]", l) and "Checklist" not in l and not l.strip().startswith("- ["):
            H("Bloqueante", f"línea {n}", f"Quedó texto de la plantilla: «{l.strip()[:120]}»")
    # Por definir (fuera del checklist y de las reglas de llenado)
    for n, l in enumerate(t.split("## Checklist")[0].splitlines(), 1):
        if l.startswith("Reglas de llenado"): continue
        for frag in re.findall(r"Por definir[^|]*", l, re.I):
            if not POR_DEFINIR_OK.search(frag):
                H("Importante", f"línea {n}", f"«{frag.strip()[:80]}» no trae responsable y fecha.",
                  "¿Quién lo define y para qué fecha?")

    # Definiciones de IDs
    actores = {r[0] for r in rows(sections(t, "## 3. Actores")) if re.match(r"A\d+", r[0])}
    entidades = dict(re.findall(r"^### (E\d+)\s*[–-]\s*(.+)$", t, re.M))
    reglas_rows = [r for r in rows(sections(t, "## 5. Reglas de negocio")) if re.match(r"RC?\d+", r[0])]
    reglas = {r[0] for r in reglas_rows}
    flujos = dict(re.findall(r"^### (F\d+)\s*[–-]\s*(.+)$", t, re.M))
    otros = set(re.findall(r"\b((?:REF|S|P|D)\d+)\s*\|", t))
    definidos = actores | set(entidades) | reglas | set(flujos) | otros
    for ref in sorted(set(re.findall(r"\b(A\d{2}|E\d{2}|R\d{2}|F\d{2})\b", t))):
        if ref not in definidos:
            H("Bloqueante", ref, f"Se cita «{ref}» pero no está definido.", comp="integridad")
    for r in reglas_rows:
        if len(r) < 3 or not r[2] or r[2].lower() == "no aplica":
            H("Importante", r[0], "La regla no está ligada a un flujo u objeto.", comp="integridad")
        if len(r) < 4 or not r[3]:
            H("Importante", r[0], "La regla no dice qué pasa si no se cumple.")

    # Entidades: estados y cambios
    for eid, nombre in entidades.items():
        blk = section(t, f"### {eid}", "### ")
        em = re.search(r"^Estados:\s*(.+)$", blk, re.M)
        if not em:
            H("Bloqueante", eid, "No dice sus estados (ni «No aplica»).")
            continue
        if em.group(1).strip().lower().startswith("no aplica"):
            continue
        estados = [re.sub(r"\s*\(.*?\)", "", e).strip().lower() for e in em.group(1).split(",")]
        cam = section(blk, "Cambios de estado", "Cambios prohibidos")
        pro = section(blk, "Cambios prohibidos", "\n- ")
        perm = {(r[0].lower(), r[1].lower()) for r in rows(cam) if len(r) >= 2}
        proh = {(r[0].lower(), r[1].lower()) for r in rows(pro) if len(r) >= 2}
        destinos = {b for _, b in perm}
        for e in estados:
            if e not in destinos:
                H("Bloqueante", eid, f"El estado «{e}» no tiene un cambio de estado que lleve a él.",
                  f"¿Cómo llega {nombre.strip()} al estado «{e}» y quién lo provoca?", comp="cobertura")
        for a, b in perm & proh:
            H("Bloqueante", eid, f"«{a} → {b}» aparece como permitido y como prohibido.",
              f"¿Se permite pasar de «{a}» a «{b}»?", comp="cobertura")
        for r in rows(cam):
            if len(r) >= 4 and r[2] == "*tiempo*" and not r[3]:
                H("Bloqueante", eid, f"«{r[0]} → {r[1]}» es por tiempo y no dice el plazo.",
                  "¿En qué plazo ocurre el cambio automático?")

    # Flujos
    usados = set()
    for fid, nombre in flujos.items():
        blk = section(t, f"### {fid}", "### ")
        usados |= set(re.findall(r"\bA\d{2}\b", blk))
        for sub in ["Camino principal", "Caminos alternos", "Casos especiales", "Cierre", "Criterios de aceptación"]:
            if sub not in blk:
                H("Bloqueante", fid, f"Falta «{sub}».", comp="cobertura")
        casos = {r[0]: r for r in rows(section(blk, "Casos especiales", "Cierre")) if r}
        for c in CASOS:
            if c not in casos:
                H("Bloqueante", fid, f"Falta el caso especial «{c}».", comp="cobertura")
                continue
            r = casos[c] + ["", "", ""]
            if not r[1]:
                H("Bloqueante", fid, f"El caso «{c}» está en blanco.", f"En {fid}, ¿qué pasa en el caso «{c}»?")
            if r[2].lower() not in TIPOS:
                H("Menor", fid, f"Tipo de error «{r[2]}» no es de la lista en «{c}».")
            if r[1].lower() != "no aplica" and r[2].lower() not in ("", "—", "-", "ninguna") and not r[3]:
                H("Bloqueante", fid, f"El caso «{c}» es un error ({r[2]}) y no trae el mensaje que ve el usuario.",
                  f"En {fid}, ¿qué mensaje ve la persona en el caso «{c}»?", comp="cobertura")
        cas = [r for r in rows(section(blk, "Criterios de aceptación", "### ")) if re.match(rf"{fid}-CA\d+", r[0])]
        if not cas:
            H("Bloqueante", fid, "No tiene criterios de aceptación con ID propio.", comp="cobertura")
        vistos = set()
        for r in cas:
            key = tuple(x.lower() for x in r[1:4])
            if key in vistos:
                H("Importante", r[0], "Criterio repetido dentro del flujo.")
            vistos.add(key)
            if len(r) < 4 or not all(r[1:4]):
                H("Importante", r[0], "El criterio no tiene Dado, Cuando y Entonces completos.")
        if "Notificaciones:" in blk and re.search(r"Notificaciones:\s*$", blk, re.M):
            H("Importante", fid, "Notificaciones en blanco (o «No aplica»).")
    for a in actores - usados:
        H("Importante", a, "El actor no aparece en ningún flujo ni dice que no participa.", comp="cobertura")
    # Criterios repetidos entre flujos
    todos = {}
    for r in rows(t):
        if re.match(r"F\d+-CA\d+", r[0]) and len(r) >= 4:
            k = tuple(x.lower() for x in r[1:4])
            if k in todos:
                H("Importante", r[0], f"Criterio idéntico a {todos[k]}.", comp="cobertura")
            todos.setdefault(k, r[0])
    # Decisiones provisionales
    for r in rows(section(t, "## Decisiones")):
        if re.match(r"D\d+", r[0]) and len(r) >= 5 and r[3].lower() == "provisional" and not r[4]:
            H("Importante", r[0], "Decisión provisional sin «Mientras tanto».",
              "Mientras se confirma, ¿qué se construye?")

def validar_json(path, schema):
    try:
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError:
        print("Instala jsonschema >= 4 para validar JSON (pip install -U jsonschema)."); sys.exit(2)
    s = json.load(open(schema, encoding="utf-8")); d = json.load(open(path, encoding="utf-8"))
    for e in Draft202012Validator(s, format_checker=FormatChecker()).iter_errors(d):
        H("Bloqueante", e.json_path, e.message[:200], comp="schema")

def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    if a[0].endswith(".json"):
        validar_json(a[0], a[a.index("--schema") + 1] if "--schema" in a else "spec.schema.json")
    else:
        validar_md(a[0], a[a.index("--modulo") + 1] if "--modulo" in a else None)
    sev = {"Bloqueante": 0, "Importante": 0, "Menor": 0}
    for h in hall: sev[h["severidad"]] += 1
    print(f"# Validación sin IA · {a[0]}\n")
    print(f"Bloqueantes: {sev['Bloqueante']} · Importantes: {sev['Importante']} · Menores: {sev['Menor']}\n")
    if hall:
        print("| id | comprobacion | severidad | ubicacion | evidencia | pregunta |")
        print("| --- | --- | --- | --- | --- | --- |")
        for h in hall:
            print(f"| {h['id']} | {h['comprobacion']} | {h['severidad']} | {h['ubicacion']} | {h['evidencia']} | {h['pregunta']} |")
    else:
        print("Sin hallazgos de estructura.")
    sys.exit(1 if sev["Bloqueante"] else 0)

if __name__ == "__main__":
    main()
