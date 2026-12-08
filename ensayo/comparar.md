# Comparar una corrida contra los hallazgos esperados

Instrucciones del agente `spec-comparador`. Corre en una **sesión distinta** de la que corrió el revisor, abierta en la carpeta `ensayo/` (así la regla que bloquea `ensayo/_clave/` para el revisor no aplica aquí).

## Entradas
- `_clave/<clave>.json`: hallazgos esperados (por ejemplo, el informe del PO sobre Involve 1.2.0), con `rid`, `resumen`, `evidencia`, `secciones` y `nota`.
- `corridas/<id>/consolidado.jsonl` y `corridas/<id>/reporte.md`: lo que encontró el revisor.

## Para cada esperado
1. Lee su `resumen`, su `nota` y sus `secciones`.
2. Busca en `consolidado.jsonl` los hallazgos que tocan las mismas subsecciones o IDs y lee su `resumen`, `pregunta` o `correccion`.
3. Marca:
   - **encontrada:** mismo problema y misma zona, aunque esté dicho con otras palabras o con otro destino.
   - **parcial:** el revisor señala la zona o el tema, pero no el problema concreto.
   - **no-encontrada:** ningún hallazgo lo cubre.
4. Escribe una línea en `corridas/<id>/comparacion/comparacion.jsonl`:
   `{"rid": "...", "resultado": "encontrada|parcial|no-encontrada", "hallazgos_revisor": ["H-BE-08"], "nota": "por qué"}`

Para los hallazgos del revisor que no corresponden a ningún esperado, escribe `corridas/<id>/comparacion/fuera-de-clave.jsonl` con `{"id", "clasificacion": "valido-nuevo|falso-positivo|tecnico", "nota"}`.

## Cuidado
- No le des el beneficio de la duda: «parcial» solo si el hallazgo del revisor llevaría a alguien a descubrir el problema concreto.
- Una persona revisa una muestra de al menos 20 «parcial» y 10 «encontrada». Si discrepa en más de 3 de cada 10, se repite la comparación.

## Métricas
```
python ensayo/scripts/metricas.py --clave _clave/<clave>.json --comparacion corridas/<id>/comparacion/comparacion.jsonl
```
Reporta por partición (afinar y medir), prioridad, quién lo encontró y destino. **Los ajustes al revisor se hacen solo mirando «afinar».** «Medir» dice si el ajuste generaliza.
