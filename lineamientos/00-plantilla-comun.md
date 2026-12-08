---
pieza: "[front | back | qa | ia]"
ticket: "[DCA-XXX]"
responsable: "[nombre]"
colaboran: ["[nombre]"]
alimenta_a: "[especialista de front | back | QA | IA] del revisor de specs"
version: 1
estado: borrador
actualizado: AAAA-MM-DD
schema_spec: "1.1"
---

# Lineamientos de [área] para la spec

> Plantilla común de la carpeta de lineamientos (DCA-170). Todas las piezas usan estas secciones, en este orden y con estos títulos, para que el juez del revisor pueda leerlas igual. Borra las notas entre `>` al llenarla.

## 1. Para qué es

> Dos o tres líneas: qué revisa este especialista y por qué importa para Producto.

## 2. Alcance

| Revisa | No revisa (lo ve otro especialista) |
| --- | --- |
| [ ] | [ ] |

> Si un tema toca a dos áreas, se dice aquí quién lo revisa y quién solo lo cita, para que el juez no reciba el mismo hallazgo dos veces.

## 3. Qué tiene que traer la spec

> Lo que este especialista necesita encontrar en la spec, citado por su sección de la spec canónica (schema 1.1). Si algo no tiene lugar en el schema, va en la sección 8 como propuesta.

| Necesito | Dónde va en la spec | Ejemplo |
| --- | --- | --- |
| [ ] | [sección o clave del schema] | [ ] |

## 4. Lineamientos genéricos

> Aplican a cualquier proyecto. Un lineamiento por fila, con ID fijo del área: `LF-01` front, `LB-01` back, `LQ-01` QA, `LIA-01` IA.

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| [LX-01] | [Regla en una frase] | [ ] | [Qué buscar y dónde] |

## 5. Lineamientos específicos por producto

### 5.1 Involve

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| [LX-I01] | [ ] | [ ] | [ ] |

> Otros productos se agregan como 5.2, 5.3… con el mismo formato.

## 6. Lista de comprobación del revisor

> Lo que el especialista aplica a una spec. Cada punto es una pregunta de sí o no, ligada a un lineamiento. Severidad común para todas las piezas.

| ID | Pregunta | Lineamiento | Severidad si falla | Dónde mirar |
| --- | --- | --- | --- | --- |
| [CX-01] | [¿…?] | [LX-01] | [Bloqueante / Importante / Menor] | [sección de la spec] |

Severidad:
- **Bloqueante:** sin esto no se puede construir o probar el flujo sin adivinar.
- **Importante:** afecta un caso alterno, especial o un rol; se puede construir lo demás.
- **Menor:** claridad, nombres o redacción.

## 7. Formato del hallazgo

Común para todos los agentes y todos los productos: `revisor-specs/formato-hallazgos.md` (contrato que valida el script: `revisor-specs/contrato/hallazgo.schema.json`). Esta pieza solo dice sus prefijos: `id` `H-[área]-NN` y `comprobacion` `C[área]-NN`.

Reglas comunes:
- Ningún especialista resuelve un hueco de negocio: si falta una decisión, `destino: po` y una pregunta con ejemplo concreto y opciones, sin proponer la respuesta.
- Lo que ya decidió el dueño, una regla o el catálogo no se vuelve a preguntar: `destino: correccion`.
- Proveedor, sandbox, llaves y ambientes nunca van al dueño: `destino: tecnico`.

## 8. Propuestas al formato de la spec

> Lo que este especialista necesita y el schema todavía no tiene. Se discute en la sesión FE + BE antes de entrar a una versión nueva del schema.

| Propuesta | Por qué | Clave sugerida |
| --- | --- | --- |
| [ ] | [ ] | [ ] |

## 9. Prueba

| Campo | Contenido |
| --- | --- |
| Qué se probó | [historia, pantalla o módulo de Involve, con versión congelada] |
| Fecha | AAAA-MM-DD |
| Hallazgos | [número por severidad] |
| Coinciden con las correcciones conocidas | [cuántos de los que ya encontraron el PO y el equipo] |
| Falsos positivos | [cuántos y por qué] |
| Ajustes hechos a la lista | [ ] |

## 10. Pendientes

| Pendiente | Responsable | Fecha |
| --- | --- | --- |
| [ ] | [ ] | AAAA-MM-DD |

## 11. Referencias

> Solo documentos a los que el equipo tiene acceso.
