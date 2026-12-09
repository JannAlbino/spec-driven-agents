#!/usr/bin/env python3
"""Índice de IDs de la fuente de verdad y de la spec.

Para cada familia de IDs del proyecto (resoluciones, parámetros, fichas, reglas…)
dice dónde se define cada ID y dónde se menciona, para que los agentes abran
solo el fragmento que necesitan. Ancla por ID, no por número de línea: la línea
es solo una ayuda y el índice se vuelve a generar cuando cambia la fuente.

Generaliza el método de Marco Márquez (encabezados + línea «Pregunta» por resolución).

Uso:
  python revisor-specs/scripts/indice.py --proyecto proyectos/involve/proyecto.json \
      [--spec ruta/a/la/spec] --salida corridas/<id>

Escribe indice.json, indice.md y resoluciones.md (lista para el verificador).
Termina con código 1 si falta alguna resolución o hay IDs definidos dos veces.
"""
import argparse, json, os, re, sys

def cargar(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def archivos_de(ruta):
    if os.path.isdir(ruta):
        return sorted(os.path.join(d, f) for d, _, fs in os.walk(ruta) for f in fs if f.endswith(".md"))
    return [ruta] if os.path.exists(ruta) else []

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proyecto", required=True)
    ap.add_argument("--spec")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--max-menciones", type=int, default=25)
    a = ap.parse_args()
    pr = cargar(a.proyecto)
    base = pr.get("raiz", ".")
    familias = {k: re.compile(v) for k, v in pr.get("ids", {}).items()}
    fuentes = [(os.path.join(base, x["archivo"]), x.get("rol", "fuente")) for x in pr.get("fuente_de_verdad", [])]
    if a.spec:
        fuentes += [(f, "spec") for f in archivos_de(a.spec)]
    fuentes = [(f, r) for f, r in fuentes if os.path.exists(f)]
    faltan = [x["archivo"] for x in pr.get("fuente_de_verdad", []) if not os.path.exists(os.path.join(base, x["archivo"]))]

    idx = {}  # id -> {familia, definiciones:[], menciones:[]}
    for ruta, rol in fuentes:
        rel = os.path.relpath(ruta).replace(os.sep, "/")
        with open(ruta, encoding="utf-8") as f:
            lineas = f.read().split("\n")
        for n, l in enumerate(lineas, 1):
            for fam, rx in familias.items():
                for m in rx.finditer(l):
                    i = m.group(0)
                    e = idx.setdefault(i, {"familia": fam, "definiciones": [], "menciones": [], "n_menciones": 0})
                    s = l.lstrip()
                    define = (s.startswith("#") and i in s[:max(40, s.find(i) + len(i) + 1)]) or \
                             re.match(r"^\|\s*" + re.escape(i) + r"\b", s) is not None
                    ref = {"archivo": rel, "linea": n, "rol": rol}
                    if define:
                        ref["titulo"] = s.lstrip("#|").strip()[:160]
                        e["definiciones"].append(ref)
                    else:
                        e["n_menciones"] += 1
                        if len(e["menciones"]) < a.max_menciones:
                            e["menciones"].append(ref)

    # Resoluciones: encabezado + pregunta, como guía para el verificador
    problemas = []
    res_cfg = pr.get("resoluciones")
    resoluciones = []
    if res_cfg:
        ruta = os.path.join(base, res_cfg["archivo"])
        if not os.path.exists(ruta):
            problemas.append(f"No existe el archivo de resoluciones {res_cfg['archivo']}")
        else:
            rx = re.compile(res_cfg["encabezado"])
            rp = re.compile(res_cfg.get("pregunta", r"\*\*Pregunta:\*\*\s*(.+)"))
            with open(ruta, encoding="utf-8") as f:
                lineas = f.read().split("\n")
            tema = ""
            for n, l in enumerate(lineas, 1):
                if re.match(r"^#{2,3} ", l):
                    tema = l.lstrip("#").strip()
                m = rx.match(l)
                if m:
                    preg = ""
                    for k in range(n, min(n + 8, len(lineas))):
                        mp = rp.search(lineas[k])
                        if mp:
                            preg = mp.group(1).strip()
                            break
                    resoluciones.append({"id": m.group(1), "linea": n, "tema": tema,
                                         "etiqueta": l[m.end():].strip(" ·_*"), "pregunta": preg[:220]})
            ids = [r["id"] for r in resoluciones]
            dup = sorted({i for i in ids if ids.count(i) > 1})
            if dup:
                problemas.append("Resoluciones repetidas: " + ", ".join(dup))
            esperado = res_cfg.get("total_esperado")
            if esperado and len(set(ids)) != esperado:
                problemas.append(f"Se esperaban {esperado} resoluciones y hay {len(set(ids))}")

    duplicadas = sorted(i for i, e in idx.items()
                        if len({(d["archivo"]) for d in e["definiciones"] if d["rol"] != "spec"}) > 1)

    os.makedirs(a.salida, exist_ok=True)
    with open(os.path.join(a.salida, "indice.json"), "w", encoding="utf-8") as f:
        json.dump({"proyecto": pr.get("producto"), "fuentes": [os.path.relpath(x).replace(os.sep, "/") for x, _ in fuentes],
                   "faltan_fuentes": faltan, "ids": idx, "resoluciones": resoluciones, "problemas": problemas},
                  f, ensure_ascii=False)
    with open(os.path.join(a.salida, "indice.md"), "w", encoding="utf-8") as f:
        f.write(f"# Índice de IDs · {pr.get('producto')}\n\n")
        f.write("Ancla por ID. La línea es una ayuda: si no cae donde dice, busca el ID.\n\n")
        if faltan:
            f.write("**Fuentes que no se encontraron:** " + ", ".join(faltan) + "\n\n")
        for fam in familias:
            ids = sorted(i for i, e in idx.items() if e["familia"] == fam)
            f.write(f"## {fam} ({len(ids)})\n\n| ID | Definido en | Menciones |\n| --- | --- | --- |\n")
            for i in ids:
                e = idx[i]
                d = "; ".join(f"{os.path.basename(x['archivo'])}:{x['linea']}" for x in e["definiciones"][:3]) or "—"
                f.write(f"| {i} | {d} | {e['n_menciones']} |\n")
            f.write("\n")
    if resoluciones:
        with open(os.path.join(a.salida, "resoluciones.md"), "w", encoding="utf-8") as f:
            f.write(f"# Resoluciones del dueño · {len(resoluciones)}\n\nFuente: `{res_cfg['archivo']}`\n\n")
            f.write("| # | ID | Línea | Tema | Etiqueta | Pregunta (recortada) |\n| --- | --- | --- | --- | --- | --- |\n")
            for n, r in enumerate(resoluciones, 1):
                f.write(f"| {n} | {r['id']} | {r['linea']} | {r['tema']} | {r['etiqueta']} | {r['pregunta'].replace('|', '/')} |\n")
    print(f"Fuentes: {len(fuentes)} · IDs: {len(idx)} · resoluciones: {len(resoluciones)}")
    for fam in familias:
        print(f"  {fam}: {sum(1 for e in idx.values() if e['familia'] == fam)}")
    if duplicadas:
        print(f"IDs definidos en más de un archivo de la fuente: {len(duplicadas)} (ver indice.json)")
    for p in problemas + [f"Falta la fuente {x}" for x in faltan]:
        print("PROBLEMA:", p)
    sys.exit(1 if problemas else 0)

if __name__ == "__main__":
    main()
