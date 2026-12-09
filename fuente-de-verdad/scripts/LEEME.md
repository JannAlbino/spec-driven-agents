# Fuente de verdad consultable

Convierte la Base de Conocimiento del producto (carpeta de Drive «04-conocimiento») en fichas por ID, para que el redactor y el revisor la consulten por partes y no la relean completa.

1. Copia los `00*.md` de Drive a `involve/` (sin cambiarles nada).
2. `python scripts/fichas.py involve involve/consultable --provisional involve/provisional-1.5.0` (se regenera completo; no se edita a mano). Quita `--provisional` cuando Drive ya traiga esas respuestas.
3. Consulta:
   - `python scripts/consultar.py involve/consultable id Q-040 PM-05`: las fichas, cada una con la resolución que la corrige.
   - `python scripts/consultar.py involve/consultable buscar "crédito de vacante"`: los IDs por término.
   - `python scripts/consultar.py involve/consultable contexto <spec o carpeta> --modulo connect --salida contexto.md`: el paquete de contexto para revisar esa spec, con la tabla de trazas (lo que la spec cita y no existe en la fuente).

Qué hace con cada archivo:
| Fuente | Se vuelve | Prioridad |
| --- | --- | --- |
| `00-RESOLUCIONES` | Una ficha por Q/EQ/D, en el módulo de su sección (connect, rh, metría, start, academy, asistente y cuenta) | 1 |
| `00-CONOCIMIENTO` | Secciones del maestro en `transversal/`; cada ROL-xx y PM-xx queda indexado por su ID | 2 |
| `00a-ANEXO-PRODUCTO` | Una ficha por KB, en su módulo según «producto» o su ruta | 3 |
| `00b-ANEXO-NEGOCIO` | Igual, en `negocio/` o en el módulo | 4 |

`indice.json` guarda, por ID: archivo, módulo, estado, origen (archivo y línea), a quién cita, quién la cita y qué resolución la corrige. Es la base del grafo y del RAG.
