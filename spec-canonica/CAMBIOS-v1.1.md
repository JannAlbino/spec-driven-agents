# Spec canónica: cambios de v1.0 a v1.1

Borrador para la sesión FE + BE. Incorpora la respuesta de BE del 2026-12-04. Cada fila se aprueba, ajusta o pospone en la sesión.

`spec.schema.json` (v1.1) y `ejemplo-vacaciones.spec.json` (spec v3) ya validan entre sí. El ejemplo de v1.0 deja de validar contra v1.1, como es de esperar.

## Cambios al schema

| # | Propuesta BE | Cambio en el schema | Obligatorio | Decisión en la sesión |
| --- | --- | --- | --- | --- |
| 1 | Más casos especiales por flujo | `casosEspeciales` pasa de 5 a 10 claves fijas: se suman `limites`, `repeticion`, `accesoAjeno`, `sistemaExterno`, `todoONada`, `sinUsuario`. Cada una acepta «no aplica». | Sí | ☐ |
| 2 | Preguntas «propuesta BE» obligatorias | `actores[].alcance`, `entidades[].unicidad`, `volumenEsperado`, `retencion`, `auditoria`, `datosSensibles`, `flujos[].integraciones` y `programado` pasan a obligatorios. | Sí | ☐ |
| 3 | Transiciones prohibidas y efectos | `entidades[].prohibidas` (desde, hacia, motivo). Cada transición lleva `efectos` (enCurso, avisos, registro). Actor `*tiempo*` para vencimientos, con `condicion` obligatoria como plazo; `*sistema*` para procesos automáticos. | Sí | ☐ |
| 4 | Criterios de aceptación | `flujos[].criteriosAceptacion` con `id` `F01-CA1`, `dado`, `cuando`, `entonces`, `validadoPor`. | Sí | ☐ |
| 5 | Glosario | `glosario[]` con `termino`, `definicion`, `evitar` (sinónimos que no se usan). | Sí, al menos un término | ☐ |
| 6 | Límites con número | `campos[].limites`: `min`, `max`, `longitudMin`, `longitudMax`, `decimales`, `formato`, `tamanoMaxMB`, `tiposArchivo`, `zonaHoraria`, `fechaMin`, `fechaMax`. | Opcional por campo; el Revisor pregunta si falta | ☐ |
| 7 | Categoría de error y mensaje | Cada caso especial pasa de texto a `{descripcion, categoria, mensaje}`. Categorías: `ninguna`, `validacion`, `sin-permiso`, `no-existe`, `conflicto`, `regla-negocio`, `no-disponible`. `mensaje` es obligatorio salvo con `ninguna`. HTTP y código técnico quedan en la interpretación. | Sí | ☐ |
| 8 | Calidad con número | `calidad`: `tiempoRespuesta`, `volumen`, `disponibilidad` obligatorios; `accesibilidad`, `navegadores` opcionales. | Sí (pueden ir «por definir») | ☐ |
| 9 | Lo que cambia el comportamiento va en la spec | Sin cambio de schema. Regla del Revisor: si una interpretación decide un *qué* (reintentar sí o no), es hallazgo para el PO. | — | ☐ |
| 10 | Tope de rondas con el PO | `meta.rondasConPO` (0 a 3). Tras tres rondas, junta de cierre y el PO decide qué entra y qué se pospone. | Opcional | ☐ |
| 11 | Decisiones completas | `decisiones[]`: `firmeza` (`firme` o `provisional`, obligatoria), `mientrasTanto` (obligatorio si es provisional), `reemplaza`. | Sí | ☐ |
| — | «Por definir» con fecha | `{"estado":"por-definir","responsable":"…","fecha":"AAAA-MM-DD"}`. | Sí | ☐ |
| — | Preguntas nuevas de BE | Repetición: caso `repeticion`. Datos sensibles: `datosSensibles` por entidad y `sensible` por campo. Dinero: `dinero` con `moneda`, `redondeo`, `impuestos` (o «no aplica»). | Sí | ☐ |

## Ajustes de FE a la propuesta

- **Preguntas condicionales.** Todas son obligatorias en la spec, pero el Redactor solo las pregunta cuando aplican por lo ya respondido (por ejemplo, `sistemaExterno` solo si hay integraciones). Si no aplican, las registra como «no aplica» y lo muestra al usuario para que lo confirme.
- **Criterios de aceptación.** El Redactor los redacta solo con lo ya confirmado y negocio los valida. Si al redactarlos aparece algo sin definir, se vuelve pregunta.
- **Calidad y límites.** Si negocio no los sabe, quedan «por definir» con el PO o BE como responsables y una fecha.
- **Tope de rondas.** Lo que no se cierra no sale solo: el PO decide en la junta de cierre.

## Lo que no está en el schema y hace el Validador

- Que todo ID citado exista y que los IDs de criterios (`F02-CA1`) correspondan a su flujo.
- Que cada estado (incluidos los de vencimiento) tenga una transición que lleve a él.
- Que ninguna transición declarada aparezca también como prohibida.
- Que `unicidad` cite claves de campo existentes.
- Que una spec en `en-revision` o `aprobada` no tenga «por definir» con fecha vencida.
- Que `rondasConPO` no se use para cerrar huecos sin decisión del PO.

## Pendientes de BE

- Co-dueño de `spec.schema.json` y del Validador.
- Compartir su lista de verificación (15 criterios, 17 escenarios) para el Revisor.
- Convocatoria y fecha de la sesión de 30 minutos.
