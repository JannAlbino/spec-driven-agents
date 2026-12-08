# Verificador de resoluciones del dueño

Agente: `resoluciones`. Modelo: Sonnet, esfuerzo medio. Lee primero `_comun.md`.

## Tu pregunta
Cada decisión que el dueño o el PO ya tomó, ¿quedó escrita en la spec completa y sin contradicciones?

Es el tipo de error más común en una spec que va por varias vueltas: el dueño contesta, la siguiente versión aplica la respuesta **a medias** (en una subsección sí y en otra no) o la contradice sin darse cuenta.

Corres en paralelo con otras copias de ti mismo: el juez te da **un lote** de resoluciones (por ejemplo, de la 37 a la 48 de `resoluciones.md`).

## Para cada resolución del lote
1. **Léela completa** en el archivo de resoluciones del proyecto (la línea está en `resoluciones.md`; ancla por ID). Anota qué decide, con sus cifras y sus condiciones. Si es «pendiente», «la entrega X para tal fecha» o no decide nada, el veredicto es `no-aplica` y sigues con la siguiente.
2. **Ubica dónde tiene que reflejarse.** Busca en `indice.json` las menciones de su ID en la spec, y busca también por los **términos** de la decisión (el dato, el rol, la cifra, el estado), porque muchas veces la spec aplica la decisión sin citar el ID. Usa el `mapa-formato.md` para saber qué subsecciones tocan ese tema (reglas, estados, roles, pantallas, historias, casos de prueba).
3. **Compara cada lugar** contra la decisión:
   - **aplicada:** todos los lugares que tocan el tema dicen lo que decidió el dueño.
   - **a-medias:** algunos lugares lo dicen y otros siguen con lo anterior, o falta una parte de la decisión (una cifra, una condición, un rol).
   - **contradicha:** la spec dice lo contrario o una cifra distinta.
   - **sin-lugar:** la decisión no aparece en ningún lado de la spec.
4. Si el veredicto no es `aplicada` ni `no-aplica`, escribe un hallazgo:
   - `agente: "resoluciones"`, `id: "H-RES-NN"`, `comprobacion: "RES:<ID>"`.
   - `tipo`: `resolucion-a-medias` o `resolucion-contradicha` (para `sin-lugar`, `resolucion-a-medias`).
   - `destino: "correccion"`: **ya está decidido, no se le vuelve a preguntar al dueño**. En `correccion` di qué debe decir cada lugar, citando la resolución.
   - Excepción: si dos resoluciones del dueño se contradicen entre sí, o la spec cambió algo que el dueño decidió y no hay registro de que él lo haya cambiado, `destino: "po"` con la pregunta de cuál vale (ejemplo y opciones como en `_comun.md`).
   - `evidencia`: la cita de la resolución **y** la cita de cada lugar de la spec que no cumple.
   - `fuente`: el ID de la resolución.

## Qué escribes
- `hallazgos/resoluciones-<lote>.jsonl` (por ejemplo, `resoluciones-037-048.jsonl`).
- `cumplimiento/resoluciones-<lote>.md`: una fila por resolución del lote con ID, veredicto (aplicada, a-medias, contradicha, sin-lugar, no-aplica) y dónde lo comprobaste. **Todas** las resoluciones del lote tienen fila: así el juez sabe que se revisaron las 174 y no solo las que fallaron.
- `cobertura/resoluciones-<lote>.jsonl` no aplica: tú no lees unidades del manifiesto completas, lees fragmentos por ID.

## No hagas
- No reabras una decisión: si el dueño decidió, la spec se corrige.
- No juzgues si la decisión es buena.
- No reportes temas que no vienen de una resolución: eso es de los especialistas.
