# Cuestionario transversal de clasificación de proyectos

Versión 1.3 · Propuesta DCA-175 · Aplica a todos los proyectos, independientemente de si incorporan IA. IA coordina la pieza inicial; no es autoridad sobre todas las áreas. Las tres dimensiones originales (volumen, seguridad y despliegue) son el mínimo del ticket, no el límite del análisis. Las áreas indicadas son interlocutores propuestos, no asignaciones formalizadas.

| ID | Dimensión | Pregunta | Evidencia requerida | Área consultada (propuesta) |
| --- | --- | --- | --- | --- |
| Q-V01 | Volumen de usuarios | ¿Cuántos usuarios registrados, activos y concurrentes se esperan por segmento y horizonte? | Usuarios, DAU/MAU si aplica, pico concurrente y previsión de crecimiento | Producto / Arquitectura |
| Q-V02 | Carga | ¿Qué operaciones síncronas, asíncronas y por lote coinciden en los picos? | req/s, trabajos/h, tamaños, ráfagas, latencias objetivo y estacionalidad | BE / QA |
| Q-V03 | Volumen de datos | ¿Cuántos registros, archivos y eventos se generan y conservan? | GB/TB, crecimiento mensual, retención, consultas y tiempos de proceso | Datos / BE |
| Q-F01 | Frontend | ¿Qué canales, dispositivos, roles, accesibilidad y capacidades offline o tiempo real requiere el producto? | Flujos, compatibilidad, objetivos de UX, restricciones del cliente | FE / Producto |
| Q-F02 | Frontend | ¿Existen necesidades obligatorias de integración visual, shell compartido o despliegue independiente de interfaces? | Dependencias de UI y decisiones vigentes; independencia justificada | FE / Arquitectura |
| Q-B01 | Backend | ¿Qué dominios, operaciones críticas, consistencia y transacciones necesita? | Flujos, límites de dominio, reglas de consistencia, latencia | BE / Producto |
| Q-B02 | Backend | ¿Qué servicios compartidos o capacidades existentes se deben reutilizar y con qué restricciones? | Inventario, contratos, disponibilidad, decisión de reutilización | BE / Arquitectura |
| Q-S01 | Seguridad | ¿Quién accede, desde dónde y con qué aislamiento de usuarios, empresas o entornos? | Actores, identidad, alcance, exposición, separación de tenants | Seguridad / BE |
| Q-S02 | Seguridad | ¿Qué clasificación de seguridad y controles son obligatorios, y quién los aprobó? | Política de clasificación, amenazas, cifrado, auditoría, gestión de secretos, segregación | Seguridad |
| Q-P01 | Datos personales | ¿Qué categorías de datos personales/sensibles se tratan, para qué, de quién y quién puede acceder? | Inventario y flujo de datos, finalidad, roles, menores si aplica | Legal / Datos / Producto |
| Q-P02 | Privacidad | ¿Qué conservación, supresión, derechos, residencia, transferencias y acceso de terceros se permiten? | Decisión Legal, restricciones contractuales, países y destinatarios | Legal / Seguridad |
| Q-I01 | Integraciones | ¿Qué sistemas, proveedores, eventos o APIs son indispensables y qué disponibilidad requieren? | Inventario de dependencias, límites, autenticación, contratos, sandbox | BE / QA |
| Q-I02 | Integraciones | ¿Qué migraciones, coexistencia, redes privadas y sincronización son obligatorias? | Origen/destino, propietarios, restricciones de corte y reconciliación | BE / Datos / DevOps |
| Q-D01 | Despliegue | ¿Dónde se aloja y expone el producto (interno, externo, SaaS, cliente, cloud, on-premise, híbrido)? | Entornos, red, ubicación, cuenta y restricciones autorizadas | DevOps / Seguridad |
| Q-D02 | Despliegue | ¿Qué partes deben escalarse, actualizarse o aislarse de manera independiente y por qué? | Requisito verificable de independencia; límites de blast radius y entrega | Arquitectura / FE / BE |
| Q-O01 | Operación | ¿Qué disponibilidad, ventanas de mantenimiento, recuperación y continuidad se requieren? | SLO/SLA, RTO/RPO, degradación, incidentes y criticidad | DevOps / QA / Producto |
| Q-O02 | Operación | ¿Qué presupuesto, equipo de soporte, observabilidad, capacidad de guardia y frecuencia de entrega existen? | Capacidad operativa, costo total previsto, restricciones de soporte | Dirección / DevOps |
| Q-L01 | Legal y regulación | ¿Qué jurisdicciones, mercados, sectores y contratos rigen el producto y sus datos? | Dictamen, obligación, versión, fecha de aplicación y dueño; no inferir por país de desarrollo | Legal / Producto |
| Q-A01 | IA | ¿Existe IA explícita o implícita, con qué finalidad, quién la utiliza y qué impacto tiene sobre personas o decisiones? | Inventario de usos, actores, autonomía, destinatarios y supervisión | IA / Producto |
| Q-A02 | IA y regulación | ¿Legal determinó aplicabilidad, rol y clasificación de riesgo bajo AI Act u otra regulación pertinente? | Jurisdicción, finalidad prevista, proveedor/desplegador, evaluación documentada, restricciones y obligaciones; N/A justificado | Legal / IA / Seguridad |
| Q-A03 | IA y operación | ¿Qué restricciones de modelos, procesamiento, proveedores, evaluación y recursos condicionan la solución? | Flujos de datos, región, presupuesto, latencia, capacidad, alternativas y dictamen | IA / QA / Legal / DevOps |
| Q-G01 | Gobierno | ¿Qué estándares de fábrica, arquitectura, seguridad, licencia o contrato son vinculantes y qué excepciones existen? | ID, versión, autoridad, vigencia y alcance de cada obligación | Arquitectura / Dirección |

## Registro de respuestas

Por pregunta: valor/unidad, alcance, horizonte, fuente/version/ubicación, estado (`confirmado`, `propuesto`, `pendiente`, `no aplica justificado`), dueño, fecha y si constituye requisito obligatorio o preferencia. No adjuntar datos personales reales ni secretos. Un dato estimado se identifica como tal. No usar N/A para una pregunta no contestada.

| ID | Respuesta / unidad | Fuente / versión | Estado | Obligación / preferencia | Dueño y fecha |
| --- | --- | --- | --- | --- | --- | --- |
| Q-V01 | Por definir | — | Pendiente | Por determinar | Por acordar |

## Referencias legales externas (orientativas, no dictamen)

- Reglamento (UE) 2024/1689, referencia normativa indicada en v1.2; verificar texto vigente con Legal: https://eur-lex.europa.eu/eli/reg/2024/1689 — verificar ámbito territorial (art. 2), prácticas prohibidas (art. 5), clasificación y excepciones (art. 6 y anexo III), rol y fechas de aplicación. El anexo III incluye determinados usos de IA de reclutamiento y selección; no significa que todo software de RR. HH. o cualquier automatización quede automáticamente clasificado como alto riesgo. Legal debe determinar aplicabilidad por uso y jurisdicción.
- México: decreto DOF 20 mar 2025 que expide la LFPDPPP, https://dof.gob.mx/nota_detalle.php?codigo=5752569&fecha=20/03/2025 ; Legal verifica texto vigente, reformas y obligaciones aplicables. Evaluar privacidad incluso si no hay IA.

La categoría regulatoria no es un perfil arquitectónico: genera obligaciones que deben contrastarse contra las capacidades demostradas de cada perfil. Un incumplimiento legal no se soluciona por elegir Plataforma.

## Dimensiones de salida

No equiparar arquitectura con riesgo. Registrar clasificación de datos, seguridad, regulación, riesgo IA, criticidad operativa y modalidad de despliegue por separado con estado, fuente y autoridad. Una pregunta puede producir varias obligaciones; si falta evidencia material, el resultado es pendiente.
