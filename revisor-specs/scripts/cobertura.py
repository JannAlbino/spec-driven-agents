#!/usr/bin/env python3
"""Control de cobertura de una corrida: ¿se leyó todo lo que se tenía que leer?

Compara `manifiesto.json` contra lo que cada agente declara haber leído completo
en `cobertura/<agente>.jsonl` (un archivo por agente, para que corran en paralelo):
  {"unidad": "2.7#03", "agente": "qa"}

Reporta:
  - unidades que nadie leyó (bloquean la firma);
  - unidades asignadas a un agente que ese agente no leyó;
  - con --bitacora, lecturas de archivos prohibidos para la corrida
    (por ejemplo, la versión corregida de la spec o las respuestas esperadas).

Uso:
  python revisor-specs/scripts/cobertura.py corridas/<id> \
      [--bitacora estado/uso/2026-12.jsonl --sesion b1424643 --prohibido 'ensayo/_clave/*' ...]

Termina con código 1 si hay unidades sin leer o lecturas prohibidas.
"""
import argparse, fnmatch, json, os, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corrida")
    ap.add_argument("--bitacora")
    ap.add_argument("--sesion", action="append", default=[])
    ap.add_argument("--prohibido", action="append", default=[])
    a = ap.parse_args()
    man = json.load(open(os.path.join(a.corrida, "manifiesto.json"), encoding="utf-8"))
    leidas = {}
    import glob
    for ruta_cob in glob.glob(os.path.join(a.corrida, "cobertura", "*.jsonl")) + [os.path.join(a.corrida, "cobertura.jsonl")]:
        if not os.path.exists(ruta_cob):
            continue
        for l in open(ruta_cob, encoding="utf-8"):
            l = l.strip()
            if l:
                r = json.loads(l)
                leidas.setdefault(r["unidad"], set()).add(r["agente"])
    nadie, faltan = [], []
    for u in man["unidades"]:
        quien = leidas.get(u["unidad"], set())
        if not quien:
            nadie.append(u)
        for g in u["agentes"]:
            if g not in quien and not (g == "juez" and "lector" in quien):
                faltan.append((u["unidad"], g))
    total = len(man["unidades"])
    print(f"Unidades: {total} · leídas por alguien: {total - len(nadie)} · sin leer: {len(nadie)}")
    for u in nadie[:60]:
        print(f"  SIN LEER {u['unidad']} ({os.path.basename(u['archivo'])}:{u['desde']}-{u['hasta']}) · asignada a {', '.join(u['agentes'])}")
    if faltan:
        print(f"Asignaciones sin cumplir: {len(faltan)}")
        for un, g in faltan[:60]:
            print(f"  {g} no leyó {un}")
    prohibidas = []
    if a.bitacora and os.path.exists(a.bitacora):
        for l in open(a.bitacora, encoding="utf-8"):
            try:
                r = json.loads(l)
            except json.JSONDecodeError:
                continue
            if a.sesion and r.get("sesion") not in a.sesion:
                continue
            ruta = (r.get("ruta") or "").replace("\\", "/")
            if ruta and any(fnmatch.fnmatch(ruta, p) for p in a.prohibido):
                prohibidas.append((r.get("ts"), r.get("rol") or r.get("agente"), ruta))
        print(f"Lecturas prohibidas: {len(prohibidas)}")
        for p in prohibidas[:30]:
            print(f"  {p[0]} {p[1]} {p[2]}")
    sys.exit(1 if nadie or prohibidas else 0)

if __name__ == "__main__":
    main()
