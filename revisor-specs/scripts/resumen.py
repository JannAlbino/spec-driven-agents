#!/usr/bin/env python3
"""Arma las tablas del reporte a partir de los hallazgos consolidados por el juez.

El juez escribe `consolidado.jsonl` (un hallazgo por línea, ya sin duplicados y con
`prioridad`). Este script calcula conteos y veredicto y escribe `tablas.md`, para
que el juez solo redacte resumen, alcance y cruces.

Uso:
  python revisor-specs/scripts/resumen.py corridas/<id> [--ronda 1]
"""
import argparse, json, os

ORD_SEV = {"Bloqueante": 0, "Importante": 1, "Menor": 2}
ORD_PRI = {"bloquea-version": 0, "bloquea-validacion": 1, "mejora": 2, None: 3}
AREA = {"FE": "Front", "BE": "Back", "QA": "QA", "IA": "IA", "ESC": "Escenarios",
        "RES": "Resoluciones del dueño", "J": "Juez · estructura", "X": "Juez · cruces", "V": "Validador"}

def celda(s):
    return str(s or "").replace("|", "/").replace("\n", " ")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corrida")
    ap.add_argument("--ronda", type=int, default=1)
    a = ap.parse_args()
    H = [json.loads(l) for l in open(os.path.join(a.corrida, "consolidado.jsonl"), encoding="utf-8") if l.strip()]
    area = lambda h: h["id"].split("-")[1]
    po = [h for h in H if h["destino"] == "po"]
    corr = [h for h in H if h["destino"] == "correccion"]
    tec = [h for h in H if h["destino"] == "tecnico"]
    abiertos = [h for h in H if h["destino"] in ("po", "correccion") and h["severidad"] in ("Bloqueante", "Importante")]
    if not abiertos:
        ver = "Firmada para desarrollo (falta el visto bueno del PO)"
    elif a.ronda >= 3 and any(h["severidad"] == "Bloqueante" for h in abiertos):
        ver = "Junta de cierre"
    else:
        ver = f"Regresa al PO (ronda {a.ronda} de 3)"
    out = [f"## Veredicto calculado\n\n**{ver}**\n",
           f"Abiertos que impiden firmar (Bloqueante o Importante, destino PO o corrección): {len(abiertos)}\n",
           "## Conteo\n", "| Área | Bloqueante | Importante | Menor | Total |", "| --- | --- | --- | --- | --- |"]
    for k in AREA:
        hs = [h for h in H if area(h) == k]
        if hs:
            c = [sum(1 for h in hs if h["severidad"] == s) for s in ORD_SEV]
            out.append(f"| {AREA[k]} | {c[0]} | {c[1]} | {c[2]} | {len(hs)} |")
    c = [sum(1 for h in H if h["severidad"] == s) for s in ORD_SEV]
    out.append(f"| **Total** | **{c[0]}** | **{c[1]}** | **{c[2]}** | **{len(H)}** |\n")
    out.append("| Destino | Hallazgos |\n| --- | --- |")
    out.append(f"| Preguntas al dueño | {len(po)} |\n| Correcciones (ya decidido) | {len(corr)} |\n| Pendientes técnicos | {len(tec)} |\n")
    srt = lambda L: sorted(L, key=lambda h: (ORD_PRI.get(h.get("prioridad")), ORD_SEV[h["severidad"]], h["id"]))
    out.append("## Preguntas para el dueño de esta ronda\n")
    for n, h in enumerate(srt(po), 1):
        p = h["pregunta"]
        out.append(f"**{n}. {celda(p['texto'])}** ({h['id']} · {h['severidad']} · {h.get('prioridad') or 'sin prioridad'})\n")
        out.append(f"Por ejemplo: {celda(p['ejemplo'])}\n")
        for o in p["opciones"]:
            out.append(f"- **{o['clave']}.** {celda(o['texto'])} → {celda(o['consecuencia'])}")
        out.append("")
    out.append("## Correcciones para quien arma la spec\n")
    out.append("| # | ID | Severidad | Prioridad | Dónde | Corrección | Fuente |\n| --- | --- | --- | --- | --- | --- | --- |")
    for n, h in enumerate(srt(corr), 1):
        donde = ", ".join(h["ubicacion"].get("ids") or [os.path.basename(x) for x in h["ubicacion"]["archivos"]])
        out.append(f"| {n} | {h['id']} | {h['severidad']} | {h.get('prioridad') or ''} | {celda(donde)} | {celda(h['correccion'])} | {', '.join(h.get('fuente', []))} |")
    out.append("\n## Pendientes técnicos (no van al dueño)\n")
    out.append("| # | ID | Severidad | Resumen | Propuesta técnica |\n| --- | --- | --- | --- | --- |")
    for n, h in enumerate(srt(tec), 1):
        out.append(f"| {n} | {h['id']} | {h['severidad']} | {celda(h['resumen'])} | {celda(h.get('propuesta_tecnica'))} |")
    out.append("\n## Todos los hallazgos\n")
    out.append("| ID | Área | Tipo | Severidad | Destino | Dónde | Resumen | Evidencia |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
    for h in sorted(H, key=lambda h: (area(h), ORD_SEV[h["severidad"]], h["id"])):
        ev = "; ".join(f"{os.path.basename(e['archivo'])}{':' + str(e['linea']) if e.get('linea') else ''} «{celda(e.get('cita') or e.get('ausente'))[:90]}»" for e in h["evidencia"][:2])
        donde = ", ".join(h["ubicacion"].get("ids") or [])
        out.append(f"| {h['id']} | {AREA.get(area(h), area(h))} | {h['tipo']} | {h['severidad']} | {h['destino']} | {celda(donde)} | {celda(h['resumen'])} | {ev} |")
    with open(os.path.join(a.corrida, "tablas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(ver)
    print(f"{len(H)} hallazgos · {len(po)} preguntas · {len(corr)} correcciones · {len(tec)} técnicos")

if __name__ == "__main__":
    main()
