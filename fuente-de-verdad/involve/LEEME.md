# Base de conocimiento de Involve (fuente de verdad)

Copia de la carpeta de Drive «04-conocimiento» (Luis Fernando Téllez), archivos del 2-dic-2026. Es la versión que estaba vigente cuando el PO corrió su revisión del 3-dic sobre la SPEC 1.2.0.

| Archivo | Qué es | Cuándo se le da al revisor |
| --- | --- | --- |
| `00-CONOCIMIENTO-INVOLVE.md` | Documento maestro v1.1 (PM-xx). Manda sobre todo lo demás. | Siempre |
| `00-RESOLUCIONES-INVOLVE-1.1.0.md` | 174 respuestas del dueño de la vuelta 1 (Q-xxx, EQ-xxx, D-xxx). Necesario para encontrar «la 1.2.0 aplicó a medias la respuesta del dueño». | Siempre |
| `00a-ANEXO-PRODUCTO-INVOLVE.md` | 479 fichas validadas de TAMA Ops (KB-xxxxxxxx), al 30-nov: producto, roles, reglas, respuestas, datos. | Siempre (buscar por tema, no leer completo) |
| `00b-ANEXO-NEGOCIO-INVOLVE.md` | 355 fichas de comercial, marketing, cultura y procesos internos. | Solo para 2.16 y 6.x de Product Marketing, Operación o Capacitación |

Jerarquía: 00-RESOLUCIONES > 00-CONOCIMIENTO > anexos > prototipo.

Nota: el paquete 1.2.0 trae su propia copia de 00 (v1.2) y 00-R, un poco más nuevas que estas. Para el ensayo se usan las de esta carpeta, que son las que tuvo el PO.

## Ojo con `vigente-1.3.0/`

Esos dos archivos salieron del **paquete de specs 1.3.0** (la spec de negocio), no de Drive. No son fuente de verdad: la spec no puede ser su propia referencia. La fuente es lo que esté en «04-conocimiento» de Drive. Cuando Luis Fernando suba ahí la vuelta 2 (Q-192 a Q-213), se copia a esta carpeta y se regenera `consultable/`.

## `consultable/`

La misma fuente en fichas por ID. Se genera con `../scripts/fichas.py`; ver `../scripts/LEEME.md`.
