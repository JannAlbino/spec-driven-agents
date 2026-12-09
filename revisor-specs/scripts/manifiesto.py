#!/usr/bin/env python3
"""Manifiesto de cobertura de una corrida del revisor.

Parte la spec en unidades de lectura de tamaño acotado y asigna cada unidad a
los agentes que deben leerla, según `asignacion` del proyecto. Así la cobertura
la decide el orquestador y no cada agente.

Uso:
  python revisor-specs/scripts/manifiesto.py \
      --proyecto proyectos/involve/proyecto.json \
      --spec ruta/a/la/spec \
      --corrida corridas/2026-12-08-involve-1.2.0

Escribe en la carpeta de la corrida:
  manifiesto.json   unidades con archivo, líneas, tamaño y agentes asignados
  manifiesto.md     la misma tabla para personas
  cobertura/        cada agente escribe ahí <agente>.jsonl con las unidades que leyó completas
  hallazgos/        cada agente escribe ahí <agente>.jsonl con sus hallazgos
  extracciones/     el lector escribe ahí una ficha por unidad grande
"""
import argparse, fnmatch, json, os, re, sys

def cargar(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def clave_archivo(nombre, patron):
    """Saca la clave de asignación del nombre del archivo (por ejemplo, 2_7-historias.md -> 2.7)."""
    m = re.match(patron, nombre)
    if not m:
        return None
    return m.group(1).replace("_", ".")

def partir(lineas, umbral):
    """Corta en unidades de hasta `umbral` caracteres, prefiriendo encabezados (#, ##, ###)
    y, dentro de una sección enorme, líneas en blanco o fin de tabla."""
    unidades, inicio, tam = [], 0, 0
    def es_corte(i):
        l = lineas[i]
        return bool(re.match(r"^#{1,3} ", l))
    i = 0
    n = len(lineas)
    while i < n:
        largo = len(lineas[i]) + 1
        if tam > 0 and tam + largo > umbral:
            # busca hacia atrás un buen punto de corte dentro de la unidad actual
            corte = None
            for j in range(i, max(inicio, i - 400), -1):
                if es_corte(j):
                    corte = j
                    break
            if corte is None or corte <= inicio:
                for j in range(i, max(inicio, i - 400), -1):
                    if lineas[j - 1].strip() == "" or (lineas[j - 1].startswith("|") and not lineas[j].startswith("|")):
                        corte = j
                        break
            if corte is None or corte <= inicio:
                corte = i
            unidades.append((inicio, corte))
            inicio, tam = corte, sum(len(x) + 1 for x in lineas[corte:i])
        tam += largo
        i += 1
    if inicio < n:
        unidades.append((inicio, n))
    # une unidades diminutas (un encabezado suelto) con la siguiente
    minimo = umbral // 10
    tam_de = lambda a, b: sum(len(x) + 1 for x in lineas[a:b])
    unidas = []
    for u in unidades:
        if unidas and tam_de(*unidas[-1]) < minimo:
            unidas[-1] = (unidas[-1][0], u[1])
        else:
            unidas.append(u)
    if len(unidas) > 1 and tam_de(*unidas[-1]) < minimo:
        ult = unidas.pop()
        unidas[-1] = (unidas[-1][0], ult[1])
    return unidas

def titulo(lineas, a, b):
    for l in lineas[a:b]:
        if l.startswith("#"):
            return l.lstrip("#").strip()[:90]
    return lineas[a].strip()[:90] if a < len(lineas) else ""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proyecto", required=True)
    ap.add_argument("--spec", required=True, help="Carpeta o archivo .md de la spec")
    ap.add_argument("--corrida", required=True)
    a = ap.parse_args()

    pr = cargar(a.proyecto)
    cfg = pr.get("manifiesto", {})
    umbral = int(cfg.get("umbral_caracteres", 60000))
    patron = cfg.get("clave_de_archivo", r"^([0-9]+(?:[._][0-9]+)?[a-z]?|00-R|00)[-_]")
    excluir = cfg.get("excluir", ["_indice.md", "_version.md"])
    asignacion = cfg.get("asignacion", {})
    por_omision = cfg.get("por_omision", ["juez"])
    lector_desde = int(cfg.get("lector_desde_caracteres", umbral))

    if os.path.isdir(a.spec):
        archivos = []
        for d, subs, fs in os.walk(a.spec):  # recursivo: spec partida con transversal/ y modulos/<m>/
            subs.sort()
            archivos += [os.path.join(d, f) for f in sorted(fs)
                         if f.endswith(".md") and not any(fnmatch.fnmatch(f, e) for e in excluir)]
    else:
        archivos = [a.spec]
    if not archivos:
        sys.exit("No hay archivos .md en la spec.")

    unidades = []
    for ruta in archivos:
        nombre = os.path.basename(ruta)
        with open(ruta, encoding="utf-8") as f:
            lineas = f.read().split("\n")
        total = sum(len(x) + 1 for x in lineas)
        clave = clave_archivo(nombre, patron) or nombre
        agentes = None
        for k, v in asignacion.items():
            if k == clave or fnmatch.fnmatch(nombre, k):
                agentes = list(v)
                break
        if agentes is None:
            agentes = list(por_omision)
        partes = partir(lineas, umbral) if total > umbral else [(0, len(lineas))]
        for n, (ini, fin) in enumerate(partes, 1):
            chars = sum(len(x) + 1 for x in lineas[ini:fin])
            sub = os.path.relpath(os.path.dirname(ruta), a.spec).replace(os.sep, "/") if os.path.isdir(a.spec) else "."
            base_uid = clave if sub in (".", "") else f"{sub}/{clave}"
            uid = base_uid if len(partes) == 1 else f"{base_uid}#{n:02d}"
            asig = list(agentes)
            if total >= lector_desde and "lector" not in asig:
                asig.append("lector")
            unidades.append({
                "unidad": uid, "archivo": os.path.relpath(ruta).replace(os.sep, "/"),
                "desde": ini + 1, "hasta": fin, "caracteres": chars,
                "titulo": titulo(lineas, ini, fin), "agentes": asig,
            })

    os.makedirs(a.corrida, exist_ok=True)
    man = {"proyecto": pr.get("producto"), "spec": a.spec, "umbral_caracteres": umbral,
           "unidades": unidades}
    with open(os.path.join(a.corrida, "manifiesto.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    with open(os.path.join(a.corrida, "manifiesto.md"), "w", encoding="utf-8") as f:
        f.write(f"# Manifiesto de lectura · {pr.get('producto')}\n\n")
        f.write(f"Spec: `{a.spec}` · {len(archivos)} archivos · {len(unidades)} unidades · umbral {umbral:,} caracteres\n\n")
        f.write("| Unidad | Archivo | Líneas | Caracteres | Agentes | Título |\n| --- | --- | --- | --- | --- | --- |\n")
        for u in unidades:
            f.write(f"| {u['unidad']} | {os.path.basename(u['archivo'])} | {u['desde']}–{u['hasta']} | {u['caracteres']:,} | {', '.join(u['agentes'])} | {u['titulo'].replace('|', '/')} |\n")
    for sub in ("cobertura", "hallazgos", "extracciones"):
        os.makedirs(os.path.join(a.corrida, sub), exist_ok=True)
    por_agente = {}
    for u in unidades:
        for g in u["agentes"]:
            por_agente[g] = por_agente.get(g, 0) + 1
    print(f"{len(archivos)} archivos · {len(unidades)} unidades")
    print("Unidades por agente: " + ", ".join(f"{k} {v}" for k, v in sorted(por_agente.items())))

if __name__ == "__main__":
    main()
