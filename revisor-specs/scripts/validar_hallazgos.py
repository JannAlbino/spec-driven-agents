#!/usr/bin/env python3
"""Valida los hallazgos de una corrida contra el contrato y contra los archivos citados.

Revisa cada línea de los .jsonl de la carpeta `hallazgos/` de la corrida:
  1. que cumpla `revisor-specs/contrato/hallazgo.schema.json`;
  2. que los IDs no se repitan;
  3. que cada cita exista en el archivo citado (cerca de la línea, si la da).

Uso:
  python revisor-specs/scripts/validar_hallazgos.py corridas/<id> [--raiz .]

Termina con código 1 si hay hallazgos que no cumplen el contrato. Las citas que no
aparecen se reportan como aviso: el juez decide si el hallazgo se queda.
"""
import argparse, glob, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ESQUEMA = os.path.join(AQUI, "..", "contrato", "hallazgo.schema.json")

def normal(s):
    s = s.replace("«", "").replace("»", "").replace("“", "").replace("”", "").replace("**", "")
    return re.sub(r"\s+", " ", s).strip().lower()

def validador():
    esquema = json.load(open(ESQUEMA, encoding="utf-8"))
    try:
        import jsonschema
        v = jsonschema.Draft7Validator(esquema)
        return lambda h: [f"{'/'.join(str(x) for x in e.path) or '(raíz)'}: {e.message}" for e in v.iter_errors(h)]
    except ImportError:
        req = esquema["required"]
        enums = {k: p["enum"] for k, p in esquema["properties"].items() if "enum" in p}
        def manual(h):
            err = [f"falta {k}" for k in req if k not in h]
            err += [f"{k}: «{h[k]}» no es válido" for k, vals in enums.items() if k in h and h[k] not in vals]
            if h.get("destino") == "po" and "pregunta" not in h:
                err.append("destino po sin pregunta")
            if h.get("destino") == "correccion" and "correccion" not in h:
                err.append("destino correccion sin correccion")
            return err
        print("Aviso: sin la librería jsonschema; validación reducida.")
        return manual

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corrida")
    ap.add_argument("--raiz", default=".")
    a = ap.parse_args()
    archivos = sorted(glob.glob(os.path.join(a.corrida, "hallazgos", "*.jsonl")))
    if not archivos:
        sys.exit(f"No hay archivos en {a.corrida}/hallazgos/*.jsonl")
    valida = validador()
    cache, vistos = {}, {}
    total = malos = sin_cita = 0
    por = {}
    for arch in archivos:
        for n, l in enumerate(open(arch, encoding="utf-8"), 1):
            l = l.strip()
            if not l:
                continue
            total += 1
            donde = f"{os.path.basename(arch)}:{n}"
            try:
                h = json.loads(l)
            except json.JSONDecodeError as e:
                malos += 1
                print(f"ERROR {donde}: no es JSON ({e})")
                continue
            errs = valida(h)
            if h.get("id") in vistos:
                errs.append(f"id repetido (también en {vistos[h['id']]})")
            vistos[h.get("id")] = donde
            if errs:
                malos += 1
                print(f"ERROR {donde} {h.get('id', '?')}: " + "; ".join(errs[:4]))
            k = (h.get("severidad"), h.get("destino"))
            por[k] = por.get(k, 0) + 1
            for ev in h.get("evidencia", []):
                cita = ev.get("cita")
                if not cita:
                    continue
                ruta = os.path.join(a.raiz, ev["archivo"])
                if ruta not in cache:
                    cache[ruta] = open(ruta, encoding="utf-8").read().split("\n") if os.path.exists(ruta) else None
                lineas = cache[ruta]
                if lineas is None:
                    sin_cita += 1
                    print(f"AVISO {donde} {h.get('id')}: no existe el archivo citado {ev['archivo']}")
                    continue
                c = normal(cita)[:80]
                if ev.get("linea"):
                    i = ev["linea"]
                    zona = normal("\n".join(lineas[max(0, i - 6):i + 5]))
                    if c in zona:
                        continue
                if c not in normal("\n".join(lineas)):
                    sin_cita += 1
                    print(f"AVISO {donde} {h.get('id')}: la cita no aparece en {ev['archivo']}: «{cita[:70]}»")
    print(f"\n{total} hallazgos en {len(archivos)} archivos · {malos} no cumplen el contrato · {sin_cita} citas sin encontrar")
    for (s, d), c in sorted(por.items(), key=lambda x: str(x)):
        print(f"  {s} · destino {d}: {c}")
    sys.exit(1 if malos else 0)

if __name__ == "__main__":
    main()
