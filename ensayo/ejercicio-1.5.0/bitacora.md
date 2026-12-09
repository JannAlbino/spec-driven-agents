# Ejercicio completo · Involve 1.5.0 · «Mover candidato de etapa»

Circuito: fuente → redactor → validar → revisor → redactor (ronda con el PO) → revisor. Máximo 3 rondas.

## Intento 1 (archivado)
Redactor con el zip del módulo que armó I+D+I (`modulo-mover-de-etapa-1.5.0.zip`). Resultado: v1 en borrador, 31 preguntas abiertas, 3 bloqueantes; aplicó 3 correcciones de la fuente sin preguntar y detectó la contradicción EQ-095 ↔ D-PO-07. Se archivó porque negocio no tiene ese zip: solo tiene el paquete completo.

## Intento 2: como lo haría negocio
Negocio sube el paquete completo al Proyecto; el redactor pregunta la lista de módulos, propone historias, pantallas y palabras clave, y extrae el módulo con `extraer-modulo.py`.

| # | Paso | Estado | Inicio | Fin | Notas |
| --- | --- | --- | --- | --- | --- |
| 0 | Fuente al día | Hecho (provisional) | 9-dic | 9-dic | 1,169 fichas; 118 provisionales. Falta confirmación de Luis Fernando. Contradicción EQ-095 ↔ D-PO-07 para Luis Fernando |
| 1 | Congelar 1.5.0 | Hecho | 9-dic | 9-dic | specs/involve/paquete-1.5.0 · prototipo 1796767786-240c |
| 2 | Proyecto actualizado (instrucciones con paquete completo + extraer-modulo.py) | Pendiente | | | 30 archivos |
| 3 | Redactor: elegir módulo y extraer | Pendiente | | | ¿Negocio traía la lista de módulos? ¿El extracto coincide con el de I+D+I (62,133 caracteres)? |
| 4 | Redactor: convertir y ronda con el PO | Pendiente | | | Quién contesta como PO: Jannette |
| 5 | validar.py | Pendiente | | | |
| 6 | Revisor ronda 1 | Pendiente | | | |
| 7 | Redactor: ronda con el PO | Pendiente | | | |
| 8 | Revisor ronda 2 | Pendiente | | | |

## Qué se mide
Rondas hasta firmar; hallazgos por ronda y por destino (PO, corrección, técnico); preguntas que la fuente ya resolvía y el redactor no hizo; IDs que no cotejan; tiempo por paso.
