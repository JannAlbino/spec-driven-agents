# Tabla transversal de decisión de clasificación

Versión 1.3 · Propuesta DCA-175 · Línea 0 (monolito) y Plataforma son perfiles organizacionales; sus capacidades aprobadas aún no están disponibles. No se fija stack, umbral ni topología de Plataforma sin autoridad. La clasificación no se reduce a IA ni a tráfico. Las obligaciones regulatorias son un filtro de elegibilidad, no una taxonomía de topologías.

## Matriz de elegibilidad

| Dimensión | Preguntas | Capacidades a verificar en ambos perfiles |
| --- | --- | --- |
| Carga y datos | Q-V01–03 | Capacidad de procesamiento, almacenamiento, escalamiento y rendimiento comprobables |
| Frontend | Q-F01–02 | Canales, interoperabilidad, accesibilidad, integración y ciclo de entrega |
| Backend | Q-B01–02 | Transacciones, consistencia, límites de dominio, reutilización |
| Seguridad | Q-S01–02 | Identidad, aislamiento, controles y auditoría |
| Privacidad | Q-P01–02 | Finalidades, acceso, residencia, supresión, transferencias |
| Integración | Q-I01–02 | Contratos, disponibilidad, red, migración, coexistencia |
| Infraestructura y operación | Q-D01–02, Q-O01–02 | Entornos, escalado, despliegue, continuidad y soporte |
| Legal y gobierno | Q-L01, Q-G01 | Obligaciones, permisos, jurisdicción, políticas y excepciones |
| IA y regulación | Q-A01–03 | Autonomía, riesgo regulatorio, datos, proveedores, evaluación y costo |

Por cada requisito obligatorio, crear una fila: ID, fuente/version, criterio medible, Línea 0 (satisface/no satisface/desconocido/no aplica justificado), evidencia Línea 0, Plataforma (mismos estados), evidencia Plataforma, dueño. Una capacidad supuesta o un benchmark no comparable es desconocido. Las preferencias no compensan un incumplimiento obligatorio. El perfil puede imponer políticas adicionales: volver a evaluar cuando se identifiquen.

## Decisión

| Regla | Condición | Resultado propuesto | Criterio de decisión |
| --- | --- | --- | --- |
| C01 | Política vinculante selecciona perfil, satisface todas las obligaciones y no existe conflicto | Candidato al perfil exigido | Citar decisión vigente y evidencia por requisito. |
| C02 | Restricciones vinculantes en conflicto, uso prohibido o ningún perfil elegible satisface obligaciones (exclusión demostrada, no desconocido) | Bloqueado / escalar | No elegir perfil para compensar prohibición; resolver o redefinir alcance. |
| C03 | Falta evidencia material de requisitos, obligaciones regulatorias o capacidades de perfiles | Pendiente | Identificar pregunta, evidencia y dueño; no asumir ausencia de riesgo. |
| C04 | Línea 0 satisface todas las obligaciones; Plataforma no las satisface o no es elegible por restricción vigente | Candidato Línea 0 | Evidencia por requisito; autorización de perfil pendiente. |
| C05 | Línea 0 no satisface al menos una obligación y Plataforma satisface todas | Candidato Plataforma | Brecha concreta, capacidad demostrada y autoridad. |
| C06 | Ambos perfiles satisfacen todas las obligaciones | Candidato al perfil respaldado por preferencia ratificada; de otro modo pendiente | Comparar costo total, operación, cambio y riesgos residuales; no puntuar requisitos obligatorios. |
| C07 | Excepción material pendiente | Pendiente / escalar | Dueño, compensaciones, plazo y autoridad de excepción. |

Orden: detectar prohibiciones y conflictos (C02), excepciones materiales (C07), falta de evidencia (C03); luego C01 si existe restricción vinculante, o C04/C05/C06. Un desconocido que no cambia la decisión puede registrarse como riesgo residual solo con justificación y autoridad. No declarar aprobado hasta decisión formal. Si falta autorización legal o tratamiento de datos, mantener pendiente/bloqueado según el dictamen; no asumir ilegalidad sin dictamen.

## Ejemplos sintéticos (no umbrales ni políticas)

| Caso | Requisitos y evidencia hipotéticos | Resultado |
| --- | --- | --- |
| A | Herramienta interna, ambos perfiles cumplen controles, capacidad y operación | C06; Perfil elegido solo con preferencia ratificada |
| B | Integración obligatoria con servicio existente y despliegue independiente no cubierto por Línea 0; Plataforma demuestra cobertura completa | C05 |
| C | Datos sensibles en proyecto pequeño; no hay evidencia del aislamiento ni de las restricciones legales | C03; no asumir Plataforma |
| D | Producto público sin IA, Línea 0 cubre todos los requisitos y Plataforma está excluida por restricción vigente | C04 |
| E | IA para selección laboral con posible ámbito UE; falta clasificación jurídica y controles | C03; no determina arquitectura por sí sola |
| F | Uso declarado prohibido según dictamen aplicable | C02; rediseño o exclusión de capacidad, no cambio cosmético de perfil |
| G | Línea 0 cumple rendimiento pero no RPO obligatorio; Plataforma cumple RPO y todos los demás criterios | C05 |
| H | Restricción de residencia no satisfecha por ningún perfil | C02 |

## Resultado y aprobación

Registrar proyecto, versión de fuentes, versión de perfiles, requisitos, matriz de elegibilidad, regla Cxx, estado (pendiente/bloqueado/candidato/aprobado), perfil recomendado si aplica, restricciones, obligaciones legales, riesgos, excepciones, referencias de políticas y decisión de aprobación (nombre/fecha/evidencia). El clasificador recomienda; Arquitectura/autoridad designada aprueba con validación de las áreas pertinentes. Legal decide alcance regulatorio. Revalidar cuando cambie carga, datos, integraciones, uso de IA, jurisdicción, seguridad o despliegue.

## Decisiones pendientes

Arquitectura/Tech Lead: catálogo de perfiles, capacidades y límites medibles, preferencia y excepciones. FE/BE/Datos: integración, requisitos de dominio, persistencia y ciclo de entrega. DevOps: redes, regiones, entornos, continuidad y capacidad de soporte. Seguridad/Legal: controles y obligaciones por jurisdicción. Producto: objetivos y restricciones. Coordinación: autoridad de aprobación. Ningún umbral de volumen o riesgo se inventa.

Ver [cuestionario](project-classification-questionnaire.md) para referencias legales y evidencia.

## Fichas de perfiles y contrato

Ver [común](../profiles/common/profile.md), [Línea 0](../profiles/line-0/profile.md), [Plataforma](../profiles/platform/profile.md), [protocolo](project-classification-protocol.md) y [contrato](../schemas/project-classification-result.schema.json). C02 exige evidencia de exclusión de ambos perfiles; no confundir desconocido con no satisface. C04/C05 exigen exclusión definitiva del otro perfil, salvo política vinculante C01. Un resultado aprobado solo procede tras candidato válido y aprobación documentada.
