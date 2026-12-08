---
pieza: back
ticket: DCA-173
responsable: Iván Castro Escalona
colaboran: ["José Manuel"]
alimenta_a: especialista de back del revisor de specs
version: 1
estado: borrador
actualizado: 2026-12-07
schema_spec: "1.1"
---

# Lineamientos de back para la spec

> **Semilla para el responsable.** La armó la coordinación (DCA-170) a partir del ticket y del schema 1.1. Confirma, corrige o reemplaza cada fila; borra esta nota al terminar.

## 1. Para qué es

El especialista de back revisa que la spec diga todo lo que el servidor necesita para implementar datos, permisos, estados y reglas sin decidir nada de negocio: contratos con obligatoriedad, formato y errores; quién puede ver y tocar cada dato; qué transiciones existen y cuáles están prohibidas; y, si hay agente, con qué endpoints y scopes opera y qué deja registrado.

## 2. Alcance

| Revisa | No revisa (lo ve otro especialista) |
| --- | --- |
| Contratos de datos: campos, obligatoriedad, formato, unicidad | Pantallas, estados visuales y mensajes en pantalla (front) |
| Modelo de seguridad usuario-rol-dato | Que cada criterio tenga su prueba (QA) |
| Estados, transiciones, prohibidas y efectos que valida el servidor | Comportamiento y límites del agente como tal (IA) |
| Catálogo de endpoints y scopes que puede usar el agente |  |
| Tablas de gobierno del agente: conversación, acción, preferencia y bitácora |  |
| Retención, auditoría, datos sensibles, integraciones y procesos programados |  |

## 3. Qué tiene que traer la spec

| Necesito | Dónde va en la spec (schema 1.1) | Ejemplo |
| --- | --- | --- |
| Campos con tipo, obligatoriedad y límites | `entidades[].campos[]`, `limites` | Monto: 0.01 a 999,999.99 |
| Unicidad, volumen, retención, auditoría y datos sensibles | `entidades[].unicidad`, `volumenEsperado`, `retencion`, `auditoria`, `datosSensibles` | Una solicitud activa por colaborador y periodo |
| Estados, transiciones, prohibidas y efectos | `entidades[].estados`, `transiciones[].efectos`, `prohibidas` | Aprobada → Enviada: prohibida |
| Alcance de cada actor sobre los datos | `actores[].alcance` | A02 solo su equipo |
| Reglas con qué pasa si no se cumplen | `reglas[].siNoSeCumple` | R03 |
| Integraciones y procesos automáticos | `flujos[].integraciones`, `programado` | Vencimiento a las 72 h |
| Categoría de error por caso especial | `casosEspeciales.*.categoria` | Conflicto |
| Catálogo de endpoints y scopes del agente | **No existe todavía** (ver sección 8) |  |

## 4. Lineamientos genéricos

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| LB-01 | Cada campo tiene tipo, obligatoriedad y límites con número, o «por definir» con responsable y fecha. | Front y servidor deben validar igual. | `entidades[].campos[].limites` |
| LB-02 | Cada caso especial con error trae su categoría; el código HTTP lo decide back en su interpretación. | La categoría es de negocio; el código es técnico. | `casosEspeciales.*.categoria` |
| LB-03 | El alcance de cada actor sobre cada entidad es explícito (propio, equipo, empresa). | Define el filtro de datos en servidor. | `actores[].alcance` |
| LB-04 | Cada transición dice quién la dispara, con qué condición y qué efectos tiene; las prohibidas están listadas. | Sin esto el servidor permite saltos que negocio no quiere. | `transiciones`, `prohibidas`, `efectos` |
| LB-05 | Los vencimientos usan el actor `*tiempo*` con plazo en `condicion`. | Un proceso programado sin plazo no se puede construir. | `transiciones` con actor `*tiempo*` |
| LB-06 | Unicidad, volumen, retención y auditoría están respondidos por entidad. | Deciden índices, archivado y bitácora. | `entidades[]` |
| LB-07 | Los datos sensibles dicen cuáles son y quién puede verlos. | Decide cifrado, enmascarado y permisos. | `datosSensibles` |
| LB-08 | Si el flujo debe ser todo o nada, está dicho. | Decide transacciones. | `casosEspeciales.todoONada` |

## 5. Lineamientos específicos por producto

### 5.1 Involve

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| LB-I01 | Multiempresa: todo dato pertenece a una empresa y nunca se cruza entre empresas. | Base de la plataforma. | `casosEspeciales.accesoAjeno` |
| LB-I02 | Si hay agente: cada acción usa un endpoint del catálogo con su scope y queda en las tablas de gobierno (conversación, acción, preferencia, bitácora). | El agente no puede tener permisos fuera del modelo de seguridad. | Sección del agente (propuesta, sección 8) |
| LB-I03 | Quitar un acceso surte efecto en 5 minutos o menos. | Propuesta de back; afecta sesión y front (LF-I05). | `sinPermiso` |

## 6. Lista de comprobación del revisor

| ID | Pregunta | Lineamiento | Severidad si falla | Dónde mirar |
| --- | --- | --- | --- | --- |
| CB-01 | ¿Cada campo editable tiene tipo, obligatoriedad y límites, o «por definir» con responsable y fecha? | LB-01 | Bloqueante | `entidades[].campos[]` |
| CB-02 | ¿Cada caso especial con error trae categoría? | LB-02 | Importante | `casosEspeciales` |
| CB-03 | ¿Cada actor tiene alcance explícito sobre los datos? | LB-03 | Bloqueante | `actores[].alcance` |
| CB-04 | ¿Cada transición tiene quién, condición y efectos? | LB-04 | Bloqueante | `transiciones` |
| CB-05 | ¿Están listadas las transiciones prohibidas? | LB-04 | Importante | `prohibidas` |
| CB-06 | ¿Los vencimientos tienen plazo con número? | LB-05 | Bloqueante | actor `*tiempo*` |
| CB-07 | ¿Unicidad, volumen, retención y auditoría están respondidos? | LB-06 | Importante | `entidades[]` |
| CB-08 | ¿Los datos sensibles dicen quién puede verlos? | LB-07 | Importante | `datosSensibles` |
| CB-09 | ¿Se respondió si el flujo es todo o nada? | LB-08 | Menor | `todoONada` |
| CB-10 | ¿Ningún flujo permite ver o tocar datos de otra empresa? | LB-I01 | Bloqueante | `accesoAjeno` |
| CB-11 | Si hay agente: ¿cada acción tiene endpoint, scope y registro? | LB-I02 | Bloqueante | sección del agente |

## 7. Formato del hallazgo

Se usa el formato común de la plantilla (sección 7), con `id` `H-BE-NN` y `comprobacion` `CB-NN`.

## 8. Propuestas al formato de la spec

| Propuesta | Por qué | Clave sugerida |
| --- | --- | --- |
| Catálogo de endpoints y scopes del agente | Hoy no hay dónde decir qué puede tocar el agente. | `agentes[].herramientas[]` con `endpoint`, `scope` |
| Caso «datos existentes» (su número 12) | Pendiente para v1.2. | `casosEspeciales.datosExistentes` |
| Campos que el cliente no puede fijar | Pendiente para v1.2. | `entidades[].campos[].soloServidor` |

## 9. Prueba

| Campo | Contenido |
| --- | --- |
| Qué se probó | [historia o módulo de Involve, con versión congelada] |
| Fecha | AAAA-MM-DD |
| Hallazgos | [número por severidad] |
| Coinciden con las correcciones conocidas | [de las 263, las que tocan back] |
| Falsos positivos | [ ] |
| Ajustes hechos a la lista | [ ] |

## 10. Pendientes

| Pendiente | Responsable | Fecha |
| --- | --- | --- |
| Confirmar o reemplazar esta semilla | Iván Castro | 2026-12-08 |
| Probar contra una historia de Involve (la misma de DCA-172) | Iván Castro | 2026-12-08 |
| Comparar su schema extendido contra v1.1 | Iván Castro con José Manuel | [sesión FE + BE] |

## 11. Referencias

- `spec.schema.json` v1.1 y `ejemplo-vacaciones.spec.json`.
- Plantilla común de lineamientos (`00-plantilla-comun.md`).
