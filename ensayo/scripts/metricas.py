#!/usr/bin/env python3
"""Métricas de un ensayo: cuánto de lo esperado encontró el revisor.

Entradas:
  --clave        lista de hallazgos esperados (JSON con «filas», como el informe del PO)
  --comparacion  comparacion.jsonl del comparador: {"rid", "resultado", "hallazgos_revisor", "nota"}
                 resultado: encontrada | parcial | no-encontrada
  --excluir      rids que no cuentan (por ejemplo, los que ya no se corrigen)

La partición afinar/medir es fija (hash del rid): con «afinar» se ajustan listas y
agentes; «medir» solo se usa para saber si los ajustes generalizan. No se mira el
detalle de «medir» al ajustar.

Uso:
  python ensayo/scripts/metricas.py --clave ensayo/_clave/hallazgos-po-1.2.0.json \
      --comparacion ensayo/corridas/<id>/comparacion/comparacion.jsonl [--excluir INV110-Q-196 ...]
  python ensayo/scripts/metricas.py --clave ... --particion   (solo imprime la partición)
"""
import argparse, hashlib, json, sys

def particion(rid):
    return "medir" if int(hashlib.sha1(rid.encode("utf-8")).hexdigest(), 16) % 2 else "afinar"

def pct(a, b):
    return f"{a} ({100 * a / b:.1f} %)" if b else "0"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clave", required=True)
    ap.add_argument("--comparacion")
    ap.add_argument("--excluir", nargs="*", default=[])
    ap.add_argument("--particion", action="store_true")
    a = ap.parse_args()
    clave = json.load(open(a.clave, encoding="utf-8"))
    filas = [f for f in clave.get("filas", clave) if f["rid"] not in a.excluir]
    if a.particion:
        for f in filas:
            print(f["rid"], particion(f["rid"]))
        return
    comp = {}
    for l in open(a.comparacion, encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            comp[r["rid"]] = r
    faltan = [f["rid"] for f in filas if f["rid"] not in comp]
    if faltan:
        print(f"AVISO: {len(faltan)} esperados sin comparar (cuentan como no encontrados): {', '.join(faltan[:10])}")
    def tabla(titulo, clavefn):
        grupos = {}
        for f in filas:
            grupos.setdefault(clavefn(f), []).append(f)
        print(f"\n| {titulo} | Total | Encontradas | Parciales | No encontradas | E + P |\n| --- | --- | --- | --- | --- | --- |")
        for g, fs in sorted(grupos.items(), key=lambda x: str(x[0])):
            r = [comp.get(f["rid"], {}).get("resultado", "no-encontrada") for f in fs]
            e, p = r.count("encontrada"), r.count("parcial")
            print(f"| {g} | {len(fs)} | {e} | {p} | {len(fs) - e - p} | {pct(e + p, len(fs))} |")
    tabla("Partición", lambda f: particion(f["rid"]))
    tabla("Prioridad", lambda f: f.get("prioridad") or "sin prioridad")
    tabla("Quién lo encontró", lambda f: ", ".join(f.get("quien", [])) or "—")
    tabla("Destino en la clave", lambda f: f.get("destino") or "—")
    r = [comp.get(f["rid"], {}).get("resultado", "no-encontrada") for f in filas]
    e, p = r.count("encontrada"), r.count("parcial")
    blo = [f for f in filas if f.get("prioridad") == "bloquea-nivel"]
    rb = [comp.get(f["rid"], {}).get("resultado", "no-encontrada") for f in blo]
    print(f"\nTotal: {len(filas)} · encontradas {pct(e, len(filas))} · parciales {pct(p, len(filas))} · E + P {pct(e + p, len(filas))}")
    print(f"Bloquean la versión: {len(blo)} · encontradas {rb.count('encontrada')} · parciales {rb.count('parcial')}")

if __name__ == "__main__":
    main()
