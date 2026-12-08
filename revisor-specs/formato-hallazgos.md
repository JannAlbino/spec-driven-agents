# Formato del hallazgo

El contrato que valida el script es `contrato/hallazgo.schema.json`. Este archivo lo explica para personas. Es el mismo para todos los agentes y para cualquier producto, y sigue el formato del informe de revisión del PO: pregunta con ejemplo concreto y opciones con su consecuencia.

Cada agente escribe **un hallazgo por línea** (JSON) en `corridas/<id>/hallazgos/<agente>.jsonl`.

| Campo | Obligatorio | Contenido |
| --- | --- | --- |
| `id` | Sí | `H-<área>-NN`: `FE`, `BE`, `QA`, `IA`, `ESC` escenarios, `RES` resoluciones, `J` juez, `X` cruce, `V` validador |
| `agente` | Sí | `front`, `back`, `qa`, `ia`, `escenarios`, `resoluciones`, `juez`, `validador` |
| `comprobacion` | Sí | La regla que lo detectó: `CF-04`, `RES:Q-047`, `ESC:T`, `X:roles` o `NUEVO` |
| `tipo` | Sí | `hueco`, `contradiccion`, `ambiguedad`, `decision-implicita`, `resolucion-a-medias`, `resolucion-contradicha`, `escenario-sin-respuesta`, `estructura`, `prototipo-vs-spec` |
| `severidad` | Sí | `Bloqueante` (no se construye o prueba sin adivinar), `Importante` (caso alterno, especial o un rol), `Menor` (claridad o nombres) |
| `prioridad` | La pone el juez | `bloquea-version`, `bloquea-validacion`, `mejora` |
| `destino` | Sí | `po` (decisión de negocio), `correccion` (ya decidido; solo corregir la spec), `tecnico` (proveedor, sandbox, llaves, ambientes, arquitectura) |
| `ubicacion` | Sí | `archivos` y, si los hay, `ids` de la spec (`F02`, `RN-12`, `INV-030`) y `seccion` |
| `evidencia` | Sí | Una o más: `archivo`, `linea` y `cita` exacta; o `ausente` con dónde se buscó |
| `resumen` | Sí | Qué está mal o qué falta, en lenguaje de negocio |
| `pregunta` | Si `destino` es `po` | `texto` (una pregunta), `ejemplo` (persona, dato y momento) y 2 a 4 `opciones` con `clave`, `texto` y `consecuencia` |
| `correccion` | Si `destino` es `correccion` | Qué debe decir la spec y qué lo decide |
| `propuesta_tecnica` | No | Solo para huecos técnicos |
| `fuente` | No | IDs de la fuente de verdad: `Q-047`, `PM-12`, `KB-0d331460`, `PRV-03` |
| `relacionados` | No | Otros hallazgos del mismo tema |

Ejemplo (de otro dominio, a propósito):

```json
{"id":"H-ESC-03","agente":"escenarios","comprobacion":"ESC:C","tipo":"escenario-sin-respuesta","severidad":"Importante","destino":"po","ubicacion":{"archivos":["spec/pagos.md"],"ids":["F02","R04"]},"evidencia":[{"archivo":"spec/pagos.md","linea":88,"cita":"El precio se toma del catálogo al momento de pagar"},{"archivo":"spec/carrito.md","ausente":"Se buscó «precio» y «carrito» en F01 y R01 a R06"}],"resumen":"La spec no dice qué precio se cobra si cambia entre que la persona agrega al carrito y paga.","pregunta":{"texto":"¿Qué precio se respeta si cambia mientras la persona está pagando?","ejemplo":"Carla pone una reservación de $1,200 en su carrito, tarda 20 minutos en pagar y el precio sube a $1,350.","opciones":[{"clave":"A","texto":"Se respeta el precio del carrito por un tiempo fijo","consecuencia":"Hay que guardar el precio con vencimiento; Carla paga $1,200."},{"clave":"B","texto":"Se cobra el precio vigente y se le avisa antes de pagar","consecuencia":"Carla ve el aviso y decide; hay que construir la comparación."}]}}
```

## Además de los hallazgos
- `cobertura/<agente>.jsonl`: una línea por unidad del manifiesto leída completa.
- `cumplimiento/<agente>.md`: resultado de cada comprobación de su lista (Cumple, A medias, Falla, No aplica, No verificable), más las tablas para los cruces del juez.
