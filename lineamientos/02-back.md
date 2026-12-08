---
pieza: "back"
ticket: "DCA-173"
responsable: "José Manuel Vargas"
colaboran: ["[POR DEFINIR]"]
alimenta_a: "especialista de back del revisor de specs"
version: 3
estado: borrador
actualizado: 2026-12-07
schema_spec: "1.1"
---

# Lineamientos de back para la spec

## 1. Para qué es

Revisa que una spec traiga todo lo que el servidor necesita para construir sin adivinar: los datos
con sus límites, quién puede hacer qué sobre qué datos, los estados y transiciones que el servidor
valida, qué pasa cuando algo falla y cuánto se conservan los datos. Le importa a Producto porque
cada hueco que pasa de aquí se vuelve un error en producción o una decisión de negocio que alguien
de desarrollo toma sin querer.

## 2. Alcance

| Revisa | No revisa (lo ve otro especialista) |
| --- | --- |
| Datos: tipo, obligatorio o condicional, formato, límites con número, qué no se repite, de dónde viene cada dato | Objetivo, alcance y fuera de alcance del producto ([POR DEFINIR: juez o PO]); back solo cita si un flujo depende de algo fuera de alcance |
| Errores: que cada regla y caso especial tenga categoría y mensaje al usuario | La redacción del mensaje, pantallas, navegación y estados de pantalla (front) |
| Modelo usuario → rol → alcance del dato, incluidos quien no tiene sesión, el personal interno y los procesos automáticos | Casos de prueba y su cobertura (QA); back solo cita los IDs que deben probarse |
| Estados y transiciones que valida el servidor, incluidas las prohibidas y las que pasan solas | Qué hace y qué nunca hace el agente, con qué modelo, cómo trata lo que le devuelve una herramienta y su traza (IA, DCA-175: Rolando Sánchez con Iván Castro) |
| Integraciones, procesos programados, repeticiones, cancelaciones a la mitad y operaciones de todo o nada | Clasificación del proyecto: monolito o plataforma (IA, DCA-175) |
| Conservación, borrado, auditoría, datos personales, dinero y volumen | Decisiones de negocio: back pregunta, el PO decide |
| Agente, lado servidor: qué operaciones declara la spec que puede ejecutar, con qué alcance, qué confirma una persona, topes de uso y qué se guarda de cada conversación, acción, preferencia y bitácora. El catálogo de endpoints y scopes **se deriva en la interpretación de back** a partir de esa declaración; la spec no trae rutas | — |

**Temas compartidos (propuesta, por acordar):**
- **Agente:** back revisa la declaración por flujo, el alcance, los topes y las tablas de gobierno;
  IA revisa el comportamiento. «Quién confirmó» lo revisa IA en la traza; back solo cita que la
  bitácora lo guarde.
- **Mensajes de error:** back revisa que existan; front, cómo se leen.

## 3. Qué tiene que traer la spec

Las claves son las de nuestro schema extendido, que parte del compartido. Lo que no está en el
schema compartido v1.0 lleva «(8)» y va como propuesta en la sección 8. Pendiente: confirmar las
demás contra el schema 1.1.

| Necesito | Dónde va en la spec | Ejemplo |
| --- | --- | --- |
| Cada campo con tipo, obligatorio o condición, formato y límites | `entidades[].campos[]` · `limites` (8) | E01 Solicitud: comentario, texto, opcional, `longitudMax` 500 |
| Qué no se puede repetir y en qué alcance | `entidades[].unico` | Un correo por empresa |
| Qué campos fija el sistema y nunca el usuario | `campos[].loFijaElSistema` (8) | Estado, solicitante, fecha de envío |
| De dónde viene cada dato que no nace en este flujo | `entidades[].fuenteDeVerdad` (8) | El nombre del jefe viene del directorio de empleados |
| Qué puede y qué no puede cada actor, sobre qué datos | `actores[].puede`, `noPuede`, `alcance`, `tipo` | A02 aprueba solo solicitudes de su equipo |
| Qué puede hacer quien no tiene sesión | `actores[]` · caso especial (8) | Sin sesión solo ve la página de acceso |
| Estados, transiciones con actor y condición, prohibidas y efectos | `entidades[].estados`, `transiciones` · `transicionesProhibidas`, `efectos` (8) | Aprobada → Enviada: prohibida |
| Lo que pasa solo (vencimientos, recordatorios) | transición con actor `tiempo` y `cuando` (8) · `flujos[].programado` | Enviada sin respuesta 10 días hábiles → aviso al administrador |
| Qué pasa si no se cumple cada regla: categoría y mensaje | `reglas[].siNoSeCumple` · `categoria`, `mensaje` (8) | R01: regla de negocio, «No puedes pedir más de 10 días hábiles seguidos» |
| Casos especiales de cada flujo | `flujos[].casosEspeciales` · los 7 nuevos (8) | F02 ya atendido: «Otra persona ya respondió esta solicitud» |
| Resultado de cada flujo y sus avisos | `flujos[].cierre.resultado`, `cierre.notificaciones` | Correo y aviso en la app a A01 |
| Integraciones | `flujos[].integraciones` | Calendario: si no responde, la solicitud se aprueba y se reintenta |
| Procesos programados | `flujos[].programado` | Diario 8:00, hora de CDMX |
| Dinero | `campos[].limites.moneda`, `decimales` (8) · reglas con fórmula | MXN, 2 decimales, redondeo al centavo |
| Listas de valores | `campos[].valores` · catálogo y su administrador (8) | Motivos de rechazo: catálogo editable por RH |
| Conservación, borrado y auditoría | `entidades[].retencion`, `auditoria` | 5 años desde el cierre del ejercicio; quién aprobó y cuándo |
| Volumen esperado | `entidades[].volumenEsperado` | 2,000 solicitudes al mes |
| Datos personales y consentimiento | `entidades[].datosPersonales` (8) | Motivo médico: sensible, solo lo ve RH |
| Operaciones que puede ejecutar el agente | `flujos[].agente` (8) | F01: sí, alcance del usuario, pide confirmación |
| Calidad con número | `calidad[]` (8) | Respuesta ≤ 2 s en el 95 % de las peticiones |
| Prioridad y dependencias | `flujos[].prioridad` | F01 Debe; depende de F04 |
| Decisiones completas y preguntas cerradas | `decisiones[]`, `preguntasAbiertas[]` | D03 firme, reemplaza R04 |

## 4. Lineamientos genéricos

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| LB-01 | Todo campo dice tipo, si es obligatorio (o bajo qué condición), formato y límites con número | Front y back validan con los mismos números; sin límite, cada lado inventa uno | Cada campo tiene obligatoriedad y límites: texto con longitud máxima, número y dinero con mínimo y máximo, archivo con tamaño y formatos, fecha-hora con zona horaria; listas y archivos por registro con cantidad máxima |
| LB-02 | Lo que no se puede repetir se dice con su alcance | Define restricciones de unicidad y el error de duplicado | `entidades[].unico` lleno o «no aplica» con razón |
| LB-03 | Cada regla y caso especial dice qué pasa si no se cumple: categoría del error y mensaje al usuario | Un error sin dueño termina en un error genérico del servidor | Categoría entre validación, sin sesión, sin permiso, no encontrado, conflicto, regla de negocio, demasiado grande, límite de uso o no disponible, con su mensaje. Nunca «error interno» |
| LB-04 | El modelo usuario → rol → alcance está completo: cada actor (persona, sistema o proceso automático) dice qué puede, qué no y sobre qué datos (lo suyo, su equipo, su empresa, toda la plataforma) | Es la base de la autorización y del filtro de datos | `actores[]` con `puede`, `noPuede`, `alcance` y `tipo` |
| LB-05 | Se dice qué puede hacer quien no tiene cuenta o sesión | Lo que no se dice queda abierto o bloqueado al azar | Actor o caso explícito para «sin sesión», o «no aplica» con razón |
| LB-06 | Se dice qué pasa al intentar ver o tocar lo de otra persona u otra empresa, y lo que no existe | «Sin permiso» no cubre lo ajeno; filtrarlo mal expone datos | Caso `recursoAjeno` en cada flujo que lee o cambia datos; mensaje para «no existe» |
| LB-07 | El personal interno y los administradores pasan por las mismas reglas de negocio, salvo una excepción escrita | Un rol con privilegios que se salta validaciones deja datos fuera de regla | Cada excepción para roles con privilegios está listada en `actores[]` o en la regla |
| LB-08 | Se dice qué campos fija el sistema y nunca vienen del usuario | Estado, dueño, montos calculados o fechas que manda el usuario son una puerta abierta | Campos calculados o de control marcados como fijados por el sistema |
| LB-09 | La máquina de estados está completa: transiciones con actor y condición, las prohibidas y sus efectos | Lo que no está prohibido lo resuelve cada equipo distinto | Cada estado tiene cómo se llega y cómo se sale; prohibidas listadas; efectos sobre avisos, cobros y lo que está en curso. No se da por hecha una sola dimensión de estado: los estados que pueden convivir (cobro, tope, suscripción) van como dimensiones separadas (CB-59) |
| LB-10 | Lo que pasa solo o sin usuario es una transición más: cuándo, zona horaria, qué pasa si falla o se repite | Vencimientos y recordatorios sin regla generan avisos dobles o datos colgados | Transiciones con actor `tiempo` y `cuando`; `flujos[].programado`; caso `sinUsuario` |
| LB-11 | Se dice qué pasa si dos personas actúan sobre lo mismo y si la misma operación llega dos veces | Concurrencia y doble envío son los errores más caros de encontrar en producción | Casos `yaAtendido` y `duplicado` con comportamiento y mensaje |
| LB-12 | Las operaciones de varios pasos dicen si son todo o nada y qué se revierte | Una falla a la mitad deja datos inconsistentes | Caso `todoONada` en flujos de más de un paso o con integraciones |
| LB-13 | Se dice qué pasa si el usuario cancela o abandona a la mitad y cómo retoma | Sin regla quedan borradores huérfanos o duplicados | Alternos del flujo con cancelar, abandonar y retomar |
| LB-14 | Cada integración dice quién origina, qué datos van y vienen, cuándo, qué pasa si no responde, si se repite sin duplicar y quién es dueño del otro lado | Sin esto no hay contrato ni mensaje para la caída | `flujos[].integraciones` completo; caso `dependenciaNoDisponible` con mensaje |
| LB-15 | Cada dato que no nace en el flujo dice cuál es su fuente de verdad | Dos dueños para el mismo dato terminan en datos que no cuadran | `entidades[].fuenteDeVerdad` |
| LB-16 | Cada entidad dice cuánto se conserva, por qué, cómo se borra, qué copias se borran con ella y si se audita quién cambió qué | Retención y auditoría cambian el modelo de datos y no se agregan después | `retencion` (plazo, desde cuándo, qué se borra, fundamento) y `auditoria` llenos o «no aplica» con razón |
| LB-17 | Los datos personales o sensibles se nombran, con su consentimiento o aviso, quién los ve, si salen a un tercero (incluido un proveedor de IA) y cómo se atienden los derechos del titular | Es obligación legal y define cifrado, accesos y borrado | Campos sensibles marcados; `datosPersonales`; Legal firma |
| LB-18 | Volumen y calidad llevan número: registros al mes, usuarios a la vez, tiempo de respuesta, disponibilidad | Sin número no se dimensiona ni se prueba | `volumenEsperado` por entidad; `calidad[]` con métrica, umbral y cómo se mide |
| LB-19 | Si hay dinero: moneda, decimales, redondeo, impuestos y en qué momento se cobra o se devuelve | Un centavo de diferencia es un incidente | Campos de dinero con moneda y decimales; reglas con fórmula y ejemplo |
| LB-20 | Se dice qué pasa con los datos que ya existen o se migran y no cumplen la regla nueva | Una regla nueva sobre datos viejos rompe el arranque | Caso `datosExistentes` lleno o «no aplica» con razón |
| LB-21 | Cada aviso dice evento, quién lo origina, destinatario, canal, texto, si es obligatorio y qué pasa si se repite | Sin dueño del aviso se envía de más o de menos | `cierre.notificaciones` completo |
| LB-22 | Cada flujo dice qué queda guardado y qué ve el usuario al terminar | Es el camino feliz que se construye y se prueba primero | `cierre.resultado` |
| LB-23 | Cada regla tiene condición exacta y un ejemplo con números | «Normalmente» o «según el caso» no se pueden programar | `reglas[].descripcion` y `ejemplo`; tabla de decisión si hay varias condiciones |
| LB-24 | Un término por concepto: cada estado, rol y valor de catálogo tiene un solo nombre en toda la spec | Dos nombres para lo mismo terminan en dos estados en el código | `glosario`; búsqueda de variantes |
| LB-25 | Cada flujo tiene prioridad y sus dependencias van en la misma versión o antes | Un flujo indispensable que depende de otro de una fase posterior no se puede liberar | `flujos[].prioridad`; dependencias citadas por ID |
| LB-26 | Cada flujo dice si el agente puede ejecutarlo, con un alcance que nunca supera al del usuario, y si cambia datos pide confirmación de una persona que vence | El agente actúa a nombre de alguien; sin esto puede hacer más que su usuario. Back deriva de aquí el catálogo de endpoints y scopes | `flujos[].agente` en cada flujo, o «no aplica» si el producto no tiene agente |
| LB-27 | Para el agente se dice qué se guarda de cada conversación, acción, preferencia y bitácora, cuánto se conserva, quién lo ve, con qué alcance, y su tope de costo o de uso por conversación | Son datos nuevos, con datos personales, auditoría y costo | Las cuatro tablas de gobierno con contenido, retención, alcance y quién las ve; tope con número |
| LB-28 | Toda decisión dice quién, cuándo, si es firme o provisional (y qué se construye mientras tanto) y qué reemplaza; una spec aprobada no tiene preguntas abiertas ni «por definir» | Una respuesta vaga construida como firme es retrabajo seguro | `decisiones[]` completas; 0 `preguntasAbiertas` y 0 «por definir» al aprobar |

## 5. Lineamientos específicos por producto

### 5.1 Involve

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| LB-I01 | Cada dato dice su alcance por empresa, y qué puede hacer el personal interno de Involve sobre otra empresa | Varias empresas comparten la plataforma; el servidor aplica el aislamiento por fila y un hueco expone datos de otra empresa | `alcance` en actores y entidades; operaciones del personal interno listadas aparte |
| LB-I02 | Si cae una dependencia (correo, colas, otro servicio, IA), la spec dice qué ve el usuario | Regla del backend: cero errores del servidor por nuestra causa; solo «no disponible» controlado si cae una dependencia | `dependenciaNoDisponible` en todo flujo con integración |
| LB-I03 | Los avisos los decide el proceso donde ocurre el evento; el servicio de avisos solo los arma y entrega; solo transaccionales | Regla del backend: ningún proceso programado del servicio de avisos inicia un envío | Cada aviso cita el flujo y evento que lo origina |
| LB-I04 | Los catálogos viven en base de datos y dicen si son editables o administrados por el sistema, y quién los administra | Regla del backend: nada de catálogos en el código | Cada lista de valores apunta a un catálogo con su administrador |
| LB-I05 | Los documentos fiscales y laborales (CFDI, contratos, IMSS, nómina) se conservan al menos 5 años y nunca se borran de forma definitiva. Cada archivo del candidato (CV, foto, video) dice si se destruye o se conserva, con su plazo y su fundamento, según la decisión vigente del producto sobre su cuenta; los 30 días de destrucción quedan como valor por omisión solo si el producto no decidió otra cosa. Si la decisión del producto choca con un ADR de documentos (DOC-ADR-010 o DOC-ADR-015), se registra como escalamiento por ADR, no como hallazgo de la spec | Regla del backend sobre conservación de documentos | `retencion` de cada entidad documental y de cada archivo del candidato con el plazo, su destino y su fundamento |
| LB-I06 | Quitar un acceso (baja de usuario, cambio de rol, baja de un agente) surte efecto en 5 minutos o menos | Regla del backend sobre revocación | Flujos de baja y cambio de rol dicen el plazo |
| LB-I07 | Si una operación consume créditos: cuándo se descuentan, si se devuelven al cancelar o fallar y qué pasa si no alcanzan | Los créditos son dinero para el cliente | Regla de créditos ligada al flujo, con su caso `todoONada` |
| LB-I08 | En datos de candidatos se dice quién es el responsable del dato (empresa cliente, Involve o la evaluadora) y con qué aviso o consentimiento | Ya nos costó en psicométricas y consentimiento de correos | `datosPersonales` con responsable y consentimiento; firma de Legal |
| LB-I09 | Si el flujo usa datos que vienen del sistema anterior, se dice qué pasa con los que no cumplen las reglas nuevas | La migración mostró datos previos fuera de regla | Caso `datosExistentes` con decisión, no «no aplica» |
| LB-I10 | Cada flujo que usa datos de más de un módulo dice de qué módulo es cada dato | En Involve los módulos tienen dueños distintos; el contrato entre ellos debe salir antes de aprobar, no en el sprint | `fuenteDeVerdad` en cada entidad; el revisor registra servicios, dueños y contrato como hallazgo con `propuesta_tecnica` |

## 6. Lista de comprobación del revisor

### 6.1 Cómo se aplica

- **Aplicabilidad por tipo de entregable.** Cada CB se aplica al tipo de documento donde vive lo
  que pregunta (resoluciones, mapa de pantallas, historias, esquema, cálculo, pruebas, contratos).
  En la prueba con 1.3.0, en el bloque de datos 18 de 52 CB dieron «no aplica» por ser de flujo.
  [POR CONFIRMAR: falta marcar en la tabla de abajo a qué tipo de entregable aplica cada CB.]
- **Dónde mirar en paquetes sin schema.** La columna «Dónde mirar» usa las claves del schema. Para
  paquetes sin schema, el perfil de Involve lleva una tabla de equivalencias [POR CONFIRMAR: aún no
  está en el perfil]: `entidades[]` ↔ 3.4 y el SQL; catálogos ↔ 3.3; actores ↔ 3.2 y 6.3;
  `dependenciaNoDisponible` ↔ «Errores y respuesta del consumidor» de 6.1; `efectos` ↔ 6.2;
  `transiciones` y `transicionesProhibidas` ↔ 6.2, más los casos dorados de 6.5 y la lista de acciones
  reversibles de 1.6 (con RN-200), que es donde aparecen regresos, retiros y duplicados que 6.2 no
  tiene; `recursoAjeno` ↔ 6.3.
- **Búsqueda por términos.** El conteo de términos sirve para detectar ausencias (en 1.3.0: zona
  horaria 0, concurrencia 2, dependencia 1). Hay que excluir las columnas que copian resoluciones
  literales («Qué decide» de «Re-ejecución V2.4») y los patrones ambiguos de 5.9 («repet», «dos
  veces», «cola», «regla de negocio», «otra empresa»), y leer muestras cuando un término sale por
  plantilla (p. ej. «crédito» en 122 historias).
- **Comprobaciones que se revisan juntas.** CB-24 y CB-44 se cumplen casi siempre juntas: se revisan
  y se registran juntas.
- **CB-42 se cuenta una vez por paquete.**

### 6.2 Lista

| ID | Pregunta | Lineamiento | Severidad si falla | Dónde mirar |
| --- | --- | --- | --- | --- |
| CB-01 | ¿Cada campo tiene tipo y dice si es obligatorio o bajo qué condición? | LB-01 | Bloqueante | `entidades[].campos` |
| CB-02 | ¿Cada campo tiene límites con número? Los montos informativos (p. ej., el sueldo de una oferta) se revisan aquí: moneda, unidad y mínimo ≤ máximo | LB-01 | Bloqueante | `campos[].limites` |
| CB-03 | ¿Las listas y archivos por registro tienen cantidad máxima y el caso `limites` está lleno? | LB-01 | Importante | `casosEspeciales.limites` |
| CB-04 | ¿Se dice qué no se puede repetir y en qué alcance? Se acepta «no aplica: la entidad se puede duplicar por diseño» cuando la spec tiene una acción de duplicar o copiar | LB-02 | Importante | `entidades[].unico` |
| CB-05 | ¿Cada regla tiene categoría de error y mensaje al usuario? | LB-03 | Bloqueante | `reglas[].siNoSeCumple` |
| CB-06 | ¿Cada caso especial que aplica tiene categoría de error y mensaje? | LB-03 | Importante | `casosEspeciales` |
| CB-07 | ¿Cada actor dice qué puede, qué no y sobre qué datos, con el alcance explícito por historia (lo suyo, su equipo, su empresa, la plataforma)? Nombrar roles o «Sin permiso» no basta. El mismo actor, con el mismo permiso, en la matriz de permisos, la historia, el catálogo de herramientas del agente y la política por fila: un actor que solo aparece en una capa es hallazgo | LB-04 | Bloqueante | `actores[]`, historias |
| CB-08 | ¿Los procesos automáticos y los sistemas aparecen como actores con sus permisos? Se acepta «actor técnico» (sistema, tiempo) sin rol de negocio; si hay aislamiento por fila forzado, ¿con qué rol o alcance de datos accede a la base? | LB-04 | Importante | `actores[].tipo` |
| CB-09 | ¿Se dice qué puede hacer quien no tiene sesión? | LB-05 | Importante | `actores[]` |
| CB-10 | ¿Cada flujo que lee o cambia datos dice qué pasa con lo de otra persona o empresa, y si lo ajeno se distingue de lo que no existe (se recomienda no distinguirlo)? Se acepta una regla global con prueba; se pide por flujo solo cuando el flujo tiene una excepción | LB-06 | Bloqueante | `casosEspeciales.recursoAjeno` |
| CB-11 | ¿Se dice qué ve el usuario si lo que pide no existe, y si se distingue de lo ajeno (se recomienda no distinguirlo)? Se acepta una regla global con prueba; se pide por flujo solo cuando el flujo tiene una excepción. Para lo público o por enlace: ¿qué ve quien llega a algo que existe pero no está disponible (pausado, cerrado, lleno), y la vista pública lo permite? | LB-06 | Importante | casos especiales, mensajes |
| CB-12 | ¿Las excepciones para administradores o personal interno están escritas? | LB-07 | Importante | `actores[]`, reglas |
| CB-13 | ¿Se dice qué campos fija el sistema? En modo especialista cuenta una regla general escrita («la empresa sale de la sesión, nunca del cliente») | LB-08 | Importante | `campos[].loFijaElSistema` |
| CB-14 | ¿Cada estado tiene cómo se llega y cómo se sale, con actor y condición? ¿Toda acción de las historias, del catálogo del agente, de los casos dorados y de la lista de acciones reversibles que cambia el estado (retirar, eliminar, duplicar, cerrar en bloque) tiene su transición en la máquina? | LB-09 | Bloqueante | `entidades[].transiciones` |
| CB-15 | ¿Están las transiciones prohibidas? En máquinas ordenadas (etapas), ¿se dice si se puede regresar y saltar? ¿Cada acción que se puede deshacer o recuperar tiene su transición de regreso o está escrita como excepción a una prohibida? | LB-09 | Importante | `transicionesProhibidas` |
| CB-16 | ¿Cada transición dice sus efectos sobre avisos, cobros y lo que está en curso? Si la acción se puede deshacer y ya avisó, ¿qué aviso sale al deshacer? ¿Las transiciones de otras máquinas que meten algo en esta entidad (aceptar una invitación, postularse) revisan su estado y su cupo? | LB-09 | Importante | `transiciones[].efectos` |
| CB-17 | ¿Lo que pasa solo dice cuándo y con qué zona horaria? | LB-10 | Importante | transiciones de `tiempo`, `programado` |
| CB-18 | ¿Lo que pasa solo dice qué pasa si falla o se repite? Si es un aviso programado único, ¿tiene marca de enviado para que no salga cada día? | LB-10 | Importante | `programado`, `casosEspeciales.sinUsuario` |
| CB-19 | ¿Cada flujo dice qué pasa si otra persona ya lo atendió? | LB-11 | Importante | `casosEspeciales.yaAtendido` |
| CB-20 | ¿Cada flujo dice qué pasa si la misma operación llega dos veces? Se acepta una regla global con prueba (`Idempotency-Key` en todas las escrituras) | LB-11 | Importante | `casosEspeciales.duplicado` |
| CB-21 | ¿Los flujos de varios pasos dicen si son todo o nada? | LB-12 | Importante | `casosEspeciales.todoONada` |
| CB-22 | ¿Se dice qué pasa si el usuario cancela o abandona a la mitad y cómo retoma? | LB-13 | Importante | `flujos[].alternos` |
| CB-23 | ¿Cada integración dice qué datos van y vienen, cuándo y quién es dueño del otro lado? Una revisión automática interna (reglas o IA) que puede no responder cuenta como dependencia | LB-14 | Bloqueante | `flujos[].integraciones` |
| CB-24 | ¿Cada integración dice qué pasa si no responde y si se puede repetir sin duplicar? Se revisa y se registra junto con CB-44 | LB-14 | Bloqueante | `integraciones`, `dependenciaNoDisponible` |
| CB-25 | ¿Cada dato que no nace en el flujo dice su fuente de verdad? | LB-15 | Importante | `entidades[].fuenteDeVerdad` |
| CB-26 | ¿Cada entidad dice cuánto se conserva, cómo se borra y si se audita? ¿Cada transición y cada acción de las historias tiene su nombre en el catálogo de eventos de la bitácora? | LB-16 | Importante; Bloqueante si la entidad es de solo agregar o tiene huella encadenada (la conservación cambia el diseño físico) | `retencion`, `auditoria` |
| CB-27 | ¿Los datos personales están nombrados, con consentimiento o aviso? | LB-17 | Bloqueante. Si lo pendiente es un dictamen legal y hay compuerta de datos reales: Bloqueante para producción, Importante para construir, si el modelo ya prevé consentimiento y responsable | `datosPersonales` |
| CB-28 | ¿Se dice quién ve los datos personales, si salen a terceros y cómo se atienden los derechos del titular? | LB-17 | Importante | `datosPersonales` |
| CB-29 | ¿Hay volumen esperado por entidad (registros por entidad al mes, no volumen por cuenta)? | LB-18 | Importante | `volumenEsperado` |
| CB-30 | ¿Cada atributo de calidad tiene métrica, umbral y forma de medirlo? | LB-18 | Importante | `calidad[]` |
| CB-31 | Si hay cobros, devoluciones o precios, ¿moneda, decimales, redondeo (incluido el del desglose del impuesto: por línea o por total), impuestos, cupones o descuentos y momento de cobro? En un bloque de esquema se acota a moneda, unidad y tipo numérico. Los montos informativos (sueldo de una oferta) no se revisan aquí sino en CB-02 | LB-19 | Bloqueante | campos y reglas de dinero |
| CB-32 | ¿Se dice qué pasa con datos existentes o migrados que no cumplen? | LB-20 | Importante | `casosEspeciales.datosExistentes` |
| CB-33 | ¿Cada aviso dice evento, origen, destinatario, canal, texto y si es obligatorio? Si la acción se puede deshacer y ya avisó, ¿qué aviso sale al deshacer? | LB-21 | Importante | `cierre.notificaciones` |
| CB-34 | ¿Cada flujo dice qué queda guardado y qué ve el usuario al terminar? El resultado nombra el dato que queda guardado; la frase de plantilla no basta | LB-22 | Bloqueante | `cierre.resultado` |
| CB-35 | ¿Cada regla tiene condición exacta y un ejemplo con números? | LB-23 | Importante | `reglas[]` |
| CB-36 | ¿Cada estado, rol y valor de catálogo tiene un solo nombre en toda la spec? | LB-24 | Importante | `glosario` |
| CB-37 | ¿Cada flujo tiene prioridad y sus dependencias van en la misma versión o antes? | LB-25 | Importante | `flujos[].prioridad` |
| CB-38 | Si el producto tiene agente, ¿cada flujo dice si el agente puede ejecutarlo, con qué alcance, si pide confirmación, que vence, y qué pasa si el dato cambió antes del «sí»? Se acepta como equivalente la columna «¿Pide confirmación?» de 1.2. ¿Cada acción que la historia ejecuta «vía conversación» está en el catálogo de herramientas del agente? | LB-26 | Bloqueante | `flujos[].agente` |
| CB-39 | Si el producto tiene agente, ¿las tablas de conversación, acción, preferencia y bitácora dicen qué guardan, cuánto, quién las ve y con qué alcance? | LB-27 | Importante | agente |
| CB-40 | Si el producto tiene agente, ¿hay tope por conversación o por periodo y cliente, con número? Si falta uno, se pregunta por ambos | LB-27 | Importante | agente, `calidad[]` |
| CB-41 | ¿Cada decisión dice quién, cuándo, si es firme o provisional, qué reemplaza y su origen (dueño, PO o deducción del redactor)? | LB-28 | Importante | `decisiones[]` |
| CB-42 | ¿La spec aprobada tiene 0 decisiones abiertas que toquen la sección y bloqueen construir? Se mide sobre esas decisiones, con su fecha, no sobre la etiqueta «Aprobado por PO»; un «aprobado» con una decisión que bloquea construir es Bloqueante. Se cuenta una vez por paquete | LB-28 | Bloqueante | `preguntasAbiertas[]`, `decisiones[]` |
| CB-43 | (Involve) ¿Cada dato tiene alcance por empresa (cuenta, persona o compartido entre dos, con su regla) y está listado lo que puede hacer el personal interno? | LB-I01 | Bloqueante | `alcance` |
| CB-44 | (Involve) ¿Todo flujo con dependencia dice qué ve el usuario si no responde? Una revisión automática interna (reglas o IA) que puede no responder cuenta como dependencia. Se revisa y se registra junto con CB-24 | LB-I02 | Bloqueante | `dependenciaNoDisponible` |
| CB-45 | (Involve) ¿Cada aviso cita el flujo y evento que lo origina? | LB-I03 | Importante | `cierre.notificaciones` |
| CB-46 | (Involve) ¿Las listas de valores, incluidas las listas legales (dato sensible), apuntan a un catálogo con su administrador? | LB-I04 | Importante | `campos[].valores` |
| CB-47 | (Involve) ¿Los documentos fiscales y laborales y cada archivo del candidato tienen su plazo y destino, con fundamento? | LB-I05 | Importante | `retencion` |
| CB-48 | (Involve) ¿Las bajas y cambios de rol dicen un plazo de 5 minutos o menos, o lo cumplen por diseño? ¿Qué pasa con una confirmación abierta cuando cambia el rol? «Baja de un agente» no aplica a este producto: el agente no tiene permisos propios | LB-I06 | Importante | flujos de baja |
| CB-49 | (Involve) Si hay créditos, ¿se dice cuándo se descuentan y cuándo se devuelven, los créditos por lote (orden de gasto, el vencimiento como proceso), la carrera sobre el saldo, qué pasa con los créditos al suspender, cancelar o cerrar la cuenta, y la diferencia entre reverso técnico y devolución comercial? | LB-I07 | Bloqueante | reglas de créditos |
| CB-50 | (Involve) ¿Los datos de candidatos dicen su responsable y consentimiento? | LB-I08 | Bloqueante. Si lo pendiente es un dictamen legal y hay compuerta de datos reales: Bloqueante para producción, Importante para construir, si el modelo ya prevé consentimiento y responsable | `datosPersonales` |
| CB-51 | (Involve) ¿Los datos del sistema anterior tienen decisión para los que no cumplen? Se acepta una sección central de migración, siempre que traiga la decisión para cada entidad que se migra | LB-I09 | Importante | `datosExistentes`, sección de migración |
| CB-52 | (Involve) ¿Cada flujo que usa datos de más de un módulo dice de qué módulo es cada dato? | LB-I10 | Importante | `fuenteDeVerdad` |
| CB-53 | ¿Los CHECK, tipos, esquemas de entrada, semillas, precondiciones de transición y lo que la spec dice que vive en base coinciden con el texto, la tabla de transiciones y el catálogo? ¿Los ejemplos y bordes de cada ficha corren contra su función y su consulta, con la zona del negocio? También cubre historias y casos de prueba contra la regla vigente después de una decisión que reemplaza a otra | LB-09, LB-23 | Bloqueante cuando el choque entre texto y transiciones impide construir una historia Debe; Importante en los demás casos | `entidades[]`, `transiciones`, `reglas[].ejemplo`, SQL |
| CB-54 | ¿Las pruebas de aislamiento corren como el rol de la aplicación y cubren escritura, varios roles y lo ajeno? [POR CONFIRMAR: si es CB de Involve; la fuente no la marca CB-I aunque liga LB-I01] | LB-I01 | [POR DEFINIR] | pruebas de aislamiento |
| CB-55 | ¿Cada caso especial (ajeno, duplicado, concurrencia, sin usuario, dependencia caída, todo o nada) tiene caso de prueba o escenario de aceptación con categoría y mensaje esperados, que verifique el estado de la respuesta y lo guardado, no solo el texto en pantalla, y sin 5xx? | LB-03, LB-I02 | [POR DEFINIR] | `casosEspeciales`, casos de prueba |
| CB-56 | ¿Cada criterio de la historia es de esa historia (acción, pantalla y vacío propios), sin criterios de plantilla copiados? | LB-22 | [POR DEFINIR] | `extensiones.historias` |
| CB-57 | ¿Cada historia del corte está en un solo paquete de trabajo, y las cifras cuadran entre documentos? | LB-25 | [POR DEFINIR] | `flujos[].prioridad`, `extensiones.historias` |
| CB-58 | ¿Los códigos de error son los mismos entre capas (catálogo de contratos, máquinas de estado y reglas)? | LB-03 | [POR DEFINIR] | `reglas[].siNoSeCumple`, `transiciones`, contratos |
| CB-59 | ¿Hay estados que pueden convivir (cobro, tope, suscripción)? Entonces van como dimensiones separadas | LB-09 | [POR DEFINIR] | `entidades[].estados` |
| CB-60 | ¿La confirmación del agente la emite y la verifica el servidor (no un booleano que manda el agente)? | LB-26 | [POR DEFINIR] | `flujos[].agente` |
| CB-61 | ¿Las reglas que cambian por canal (chat contra pantalla) dicen cómo se identifica el canal? | LB-26 | [POR DEFINIR] | `flujos[].agente`, `reglas[]` |
| CB-62 | (Involve) Si la spec trae políticas por fila: ¿el contexto de la empresa es local a la transacción, las funciones con privilegios se ligan al actor y las columnas que fija el sistema no se pueden actualizar desde la sesión del usuario? | LB-I01 | Bloqueante cuando la política deja al titular del dato cambiar una columna de estado que decide otra persona, o cuando la columna abierta a la sesión deja saltar un cobro o un plazo (estado, contador de créditos, fecha de cierre); [POR DEFINIR] en los demás casos. [POR CONFIRMAR: une los dos ajustes de severidad de las pruebas; se tomó el más estricto] | políticas por fila (SQL), `campos[].loFijaElSistema` |
| CB-63 | (Involve) ¿Cada pieza transversal (bitácora, medición, avisos) dice qué servicio la escribe, cómo llega (outbox o API) y quién es su dueño? | LB-I10 | Bloqueante | `fuenteDeVerdad`, `flujos[].integraciones` |
| CB-64 | (Involve) ¿Los derivados (capa SDD, OpenAPI, tipos) coinciden con la fuente y está escrito cuál manda? [POR CONFIRMAR: la fuente la marca CB-I pero la liga a LB-28, que es genérico] | LB-28 | Importante | capas derivadas |
| CB-65 | ¿Cada acción sin sesión por enlace (evaluado, invitación, confirmar asistencia, baja de correos) dice vencimiento, si es de un solo uso y su alcance? ¿Qué ve quien llega a algo que existe pero no está disponible (pausado, cerrado, lleno), y la vista pública lo permite? | LB-05 | [POR DEFINIR] | `actores[]` · caso especial sin sesión |
| CB-66 | ¿Hay varias versiones de la misma fuente dentro del paquete, y está dicho cuál manda? | LB-28 | [POR DEFINIR] | `decisiones[]`, inventario del paquete |

## 7. Formato del hallazgo

Se usa el formato común sin cambios. Ejemplo con la spec de vacaciones:

| Campo | Contenido |
| --- | --- |
| id | `H-BE-01` |
| especialista | back |
| comprobacion | `CB-19` |
| severidad | Importante |
| ubicacion | `F02` |
| evidencia | F02 «Aprobar o rechazar» no dice qué pasa si el colaborador cancela la solicitud mientras el jefe la está aprobando |
| pregunta | Si la solicitud se cancela mientras el jefe la aprueba, ¿cuál de las dos acciones cuenta y qué ve la otra persona? |
| propuesta_tecnica | — |

Ejemplo ilustrativo de hueco técnico en Involve, donde sí va propuesta:

| Campo | Contenido |
| --- | --- |
| id | `H-BE-02` |
| especialista | back |
| comprobacion | `CB-52` |
| severidad | Importante |
| ubicacion | `F03` (ilustrativo) |
| evidencia | F03 cambia el estado de la vacante y avisa al candidato, pero no dice de qué módulo es cada dato |
| pregunta | — |
| propuesta_tecnica | El módulo de vacantes publica el evento «vacante cerrada»; el de candidatos lo consume y origina el aviso. Contrato por evento; dueño: el del módulo que publica |

## 8. Propuestas al formato de la spec

Todas están probadas en nuestro schema extendido (adjunto, con un ejemplo que valida y su generador),
salvo las marcadas «nueva».

| Propuesta | Por qué | Clave sugerida |
| --- | --- | --- |
| Siete casos especiales más por flujo | Los cinco actuales no cubren lo ajeno ni la caída de otro sistema | `flujos[].casosEspeciales.{limites, duplicado, recursoAjeno, dependenciaNoDisponible, todoONada, sinUsuario, datosExistentes}` |
| Volver obligatorias las 7 preguntas «propuesta BE», con «no aplica» como respuesta válida | Con varias empresas, alcance y retención no pueden ser opcionales | `unico`, `volumenEsperado`, `retencion`, `auditoria`, `alcance`, `integraciones`, `programado` |
| Límites por tipo de campo | Mismos números en front y back | `campos[].limites.{longitudMin, longitudMax, min, max, decimales, moneda, tamanoMaxMB, formatos, zonaHoraria, patron}` |
| Marcar campos sensibles y los que fija el sistema | Accesos, cifrado y campos que el usuario no puede mandar | `campos[].sensible`, `campos[].loFijaElSistema` |
| Tipo de actor | Procesos automáticos y sistemas también tienen permisos | `actores[].tipo` ∈ persona, sistema, proceso-automatico |
| Transiciones prohibidas y efectos; el tiempo como actor | Lo no prohibido se resuelve distinto en cada equipo | `entidades[].transicionesProhibidas`, `transiciones[].efectos`, actor `tiempo` con `cuando` |
| Categoría del error y mensaje por regla y por caso especial | Un error sin categoría termina en error genérico | `{categoria, mensaje}`; `categoria` ∈ validacion, sinSesion, sinPermiso, noEncontrado, conflicto, reglaDeNegocio, demasiadoGrande, limiteDeUso, noDisponible |
| Avisos con qué pasa si se repiten | Evita avisos dobles | `cierre.notificaciones[].siSeRepite` |
| Decisiones firmes o provisionales y qué reemplazan | Una respuesta vaga no pasa como decisión | `decisiones[].{tipo, reemplaza, reglaFinal, firmante, fechaLimite, mientrasTanto}` |
| «Por definir» con responsable y fecha | Que todo pendiente tenga dueño | `{"estado":"por-definir","responsable":"…","fecha":"AAAA-MM-DD"}` |
| Calidad con número | «Rápido» no se puede probar | `calidad[].{categoria, metrica, umbral, condicion, verificacion}` |
| Historias y criterios de aceptación como extensión opcional | QA, front y back prueban lo mismo | `extensiones.historias` (`HU-`, `CA-`) |
| Datos personales por entidad (nueva) | Obligación legal; define accesos y borrado | `entidades[].datosPersonales.{campos, responsable, consentimiento, quienVe, terceros, derechosDelTitular}` |
| Operaciones del agente por flujo (nueva) | El agente actúa a nombre de alguien; de aquí back deriva endpoints y scopes | `flujos[].agente.{permitido, alcance, confirmacion, venceEn}` |
| Fuente de verdad de cada entidad (nueva) | Un dato con dos dueños no cuadra | `entidades[].fuenteDeVerdad` |
| Dos reglas para el formato común del hallazgo (nueva) | Evitar hallazgos repetidos y que una propuesta técnica decida por negocio | Un hueco que toca dos comprobaciones se registra una vez con la de mayor severidad; un hallazgo con pregunta al PO no lleva `propuesta_tecnica` |

## 9. Prueba

> **Fuente provisional.** Las dos pruebas principales se corrieron sobre el paquete TAMA Specs 1.3.0
> de Involve y su capa SDD, porque la fuente de verdad congelada de DCA-172 (repo `mi-proyecto`,
> etiqueta `fuente-verdad-2026-12-07`) no estaba disponible. Las dos se repiten contra ella cuando
> llegue (sección 10). Ya hay una diferencia a la vista: DCA-172 describe «cerrar con motivo» y el
> paquete 1.3.0 no tiene motivo de cierre.

### 9.1 Prueba principal: «Mover de etapa»

Módulo que pidió Jannette Albino; es el mismo de la prueba de front (DCA-171), así que sirve para
comparar. Detalle: adjunto `02-back-prueba-mover-etapa.md`.

| Campo | Contenido |
| --- | --- |
| Qué se probó | Módulo «Mover de etapa» de involve·connect® del paquete TAMA Specs 1.3.0 y su capa SDD (pantalla 004), con la versión 2 de esta lista (28 LB, 10 LB-I, 66 CB). Alcance: INV-030 (INV-F-051) y las historias que mueven la misma postulación (INV-029, INV-028, INV-217, INV-216, INV-019); pantallas INV-P-22, INV-P-24 e INV-P-06; contrato CT-11; las transiciones de la postulación de 6.2 con sus prohibidas; RN-07, RN-09, RN-10, RN-131, RN-143, RN-158 y RN-200; 6.3, 6.5 y 1.6; SQL de `postulacion`, `accion_agente` y `bitacora`, la política por fila 047 y los esquemas de entrada; CP-0186 a CP-0190, CP-6028 y AC-02, 30, 41, 45. Un revisor. **Fuente provisional:** paquete 1.3.0, porque la fuente de verdad congelada de DCA-172 no estaba disponible; se repite contra ella |
| Fecha | 2026-12-07 |
| Hallazgos | 13: 6 Bloqueantes, 6 Importantes y 1 Menor. Cobertura de los 66 CB: 31 con hallazgo, 18 cumplen (3 por regla global), 10 no aplican, 6 son hallazgos del paquete que no se repiten y CB-42 se cuenta una vez por paquete. Los Bloqueantes: regresar y saltar de etapa sin regla (H-BE-01); recuperar un descartado choca con una transición prohibida (H-BE-02); el agente se contradice entre capas (H-BE-03); la confirmación es un booleano que manda quien llama y la tarjeta no vence (H-BE-04); escritura sin 503 y códigos fuera del catálogo (H-BE-05); `detalle` de CT-11 sin esquema y la acción con tres nombres (H-BE-06) |
| Coinciden con las correcciones conocidas | 13 de 13 tocan algo ya conocido: 2 por completo (H-BE-05 y H-BE-07) y 11 en parte. Lo nuevo dentro de ellos: regresar y saltar de etapa, INV-029 contra la prohibida de 6.2, «La IA nunca» de 6.3 contra INV-030, el camino de pantalla por el contrato del agente, tres nombres para la acción, el aviso al pasar a Finalistas y al deshacer, `accion_agente` sin `usuario_id` y el CHECK de etapa que mezcla prácticas. Referencias: la prueba sobre el paquete completo (9.4) y el análisis consolidado de back del paquete 1.3.0 |
| Falsos positivos | Ningún hallazgo se retiró. De la lista: CB-14 daba falso «cumple» con el regreso de etapa (Finalistas tiene salidas, pero no hay regreso); CB-17 y CB-18 marcarían como hueco del módulo el cierre automático, que es de Vacante. Los falsos positivos de la v1 en CB-10, CB-11 y CB-20 no se repitieron gracias a la regla global de la v2 |
| Ajustes hechos a la lista | 7, aplicados en la versión 3: CB-15 (regresar, saltar y deshacer frente a prohibidas), CB-07 (el mismo actor en permisos, historia, herramientas del agente y política por fila), CB-38 (acción «vía conversación» en el catálogo de herramientas), CB-33 y CB-16 (aviso al deshacer lo ya avisado), severidad de CB-62 y de CB-53 (Bloqueante en los casos dichos) y la equivalencia de 6.1 «Dónde mirar» con la lista de acciones reversibles de 1.6. Ningún lineamiento nuevo |

### 9.2 Prueba principal: «Vacantes»

Módulo de muestra de DCA-172, el que ese ticket fija para las pruebas de front, back e IA. Detalle:
adjunto `02-back-prueba-vacantes.md`.

| Campo | Contenido |
| --- | --- |
| Qué se probó | Módulo «Vacantes» de involve·connect®: crear y publicar (INV-014, INV-005), editar (INV-032 y las ediciones por campo INV-001, INV-002, INV-243, INV-229, INV-244, INV-219), pausar, reactivar y cerrar (INV-020), duplicar (INV-241), lista y detalle (INV-009, INV-027, INV-004), retiro por operación interna (INV-012) y la vista pública (CT-23, INV-P-179, RN-199); pantallas INV-P-21, 22, 23, 177, 179 y 26; CT-11, CT-23 y CT-05; la máquina de la vacante de 6.2 con sus prohibidas; RN-01, 08, 135-138, 184, 185, 199, 200 y 205; créditos y cupo de 4.4; 6.3, 6.5 y 1.6; SQL de `vacante` y `credito_movimiento`, política 047, esquemas de entrada y catálogo de eventos de la bitácora; sus casos de 5.9 y las pruebas P1, P2, P12 y P13; capa SDD 003, 004 y 005. Lista versión 2 (28 LB, 10 LB-I, 66 CB). Un revisor. **Fuente provisional:** paquete 1.3.0 y su capa SDD, porque la fuente de verdad congelada de DCA-172 no estaba disponible; se repite contra ella |
| Fecha | 2026-12-07 |
| Hallazgos | 21: 11 Bloqueantes, 9 Importantes y 1 Menor. Cobertura de los 66 CB: 43 con hallazgo, 3 cumplen (2 por regla global), 4 no aplican, 15 son hallazgos del paquete que no se repiten y CB-42 se cuenta una vez por paquete. Los Bloqueantes: cupo contra crédito al publicar (H-BE-01); publicar sin contrato con el módulo de créditos (H-BE-02); revisión automática sin contrato ni caída (H-BE-03); retiro de operación interna sin transición (H-BE-04); editar sin reglas (H-BE-05); columnas de cobro editables desde la sesión (H-BE-06); límites de campos, 70 contra 200 y sin `CHECK` de estado (H-BE-07); «mis vacantes» sin modelo (H-BE-08); pausar o cerrar con criterios de plantilla y sin motivo (H-BE-09); duplicar con tres resultados (H-BE-10); el borrador sin nacimiento ni salida (H-BE-11) |
| Coinciden con las correcciones conocidas | 21 de 21 revisados: 1 casi por completo (alcance «mis vacantes»), 14 en parte y 6 nuevos (editar, duplicar, invitación aceptada en vacante cerrada, vista pública de pausada o cerrada, eventos de bitácora que faltan, columna «Prohibido» corrida). Con «Mover de etapa» no se repite ninguno: lo común (CT-11 solo con 500, tarjeta que no vence, confirmación con booleano) se cita. Referencias: la prueba sobre el paquete completo (9.4), la prueba de «Mover de etapa» y el análisis consolidado de back del paquete 1.3.0 |
| Falsos positivos | Ningún hallazgo se retiró. De la lista: riesgo en CB-04 (la vacante no es única por diseño, porque se duplica) y sobre-severidad de CB-31 aplicada al sueldo de una oferta. Falsos «cumple»: CB-14 (Activa y Pausada tienen entrada y salida, pero el retiro y duplicar no tienen transición) y CB-15/CB-16 entre máquinas (aceptar una invitación mete gente a una vacante cerrada). CB-10, CB-11, CB-20 y CB-34 salieron bien con la redacción v2 |
| Ajustes hechos a la lista | 10, aplicados en la versión 3: CB-14 (toda acción que cambia estado tiene transición), CB-16 (transiciones de otras máquinas revisan el estado), CB-31 (solo cobros; lo informativo va a CB-02), CB-04 («no aplica» por duplicar), CB-53 (historias y casos contra la regla vigente), CB-11 y CB-65 (público: existe pero no disponible), CB-26 (cada acción con su evento de bitácora), severidad Bloqueante de CB-62 cuando se salta un cobro o un plazo, CB-23 y CB-44 (revisión automática interna como dependencia) y «Dónde mirar» con casos dorados y acciones reversibles. Ningún lineamiento nuevo |

**Cómo quedaron los 17 ajustes en la v3.** Tocan 16 CB (CB-02, 04, 07, 11, 14, 15, 16, 23, 26, 31,
33, 38, 44, 53, 62 y 65) y el método de 6.1. Choque entre ajustes: solo la severidad de CB-62, que
las dos pruebas proponen subir a Bloqueante por condiciones distintas; se unieron las dos condiciones
(la más estricta) y queda [POR CONFIRMAR]. CB-53 queda con severidad definida (Bloqueante o
Importante según el caso).

### 9.3 Cruce con front e IA

| Hallazgo de otro equipo | Estado | Qué dice back |
| --- | --- | --- |
| **H-FE-03** (front, DCA-171) · regresar de etapa; mover a Contratado, Descartado o ya movido | Confirmado | Back llega a lo mismo con H-BE-01 y H-BE-02 de «Mover de etapa», y agrega la contradicción de INV-029 con la prohibida de 6.2 y el salto de etapa. Lo detectan CB-15 y CB-53; CB-14 no (falso «cumple», corregido en la v3) |
| **H-FE-04** (front, DCA-171) · quién puede mover de etapa | Confirmado en lo de servidor | Back llega a lo mismo con H-BE-03 (el agente) y H-BE-07 (la política por fila deja a la candidata cambiar su propia etapa). La pantalla INV-P-24 sin historia es de front |
| **C-BE-01** (Rolando Sánchez, IA) · roles distintos entre 6.3 e INV-030 | Confirmado solo en parte | Los roles humanos coinciden en 6.3 e INV-030 (Titular, RH y Reclutador). Lo que difiere es el actor IA: 6.3 dice «La IA nunca» y INV-030 se pide en la conversación y se ejecuta por el contrato «Acción del agente» (H-BE-03). Pendiente confirmar con Rolando a cuál de los dos se refiere |

### 9.4 Antecedente: prueba provisional sobre el paquete 1.3.0 completo

Antes de las dos pruebas por módulo se corrió la versión 1 de la lista (28 LB, 10 LB-I, 52 CB) sobre
el paquete TAMA Specs 1.3.0 completo y su capa SDD, con seis revisores, uno por bloque, el
2026-12-07. Dio 164 hallazgos (55 Bloqueantes, 97 Importantes, 12 Menores) que se juntan en 44
temas (26 Bloqueantes, 17 Importantes, 1 Menor); 77 de 164 (47 %) ya eran conocidos por completo o
en parte. Falsos positivos de la lista: LB-I05 / CB-47, que daba por hecha la destrucción de los
archivos del candidato a 30 días contra una decisión firmada (Q-204 B), y patrones de búsqueda de
texto que no significaban lo que buscaban. De ahí salieron los 39 ajustes de la versión 2: 14
comprobaciones nuevas (CB-53 a CB-66), 22 cambios a comprobaciones y lineamientos existentes, la
nueva redacción de LB-I05 y CB-47 y 2 ajustes de método.

Conteo vigente (versión 3): 28 LB, 10 LB-I, 66 CB (CB-43…CB-52 y CB-62…CB-64 de Involve). La
versión 3 no agrega lineamientos ni comprobaciones: aplica los 17 ajustes de las dos pruebas. Quedan
con severidad [POR DEFINIR] CB-54 a CB-61, CB-65 y CB-66, y CB-62 fuera de los casos ya fijados.

Pruebas previas, fuera de Involve: la lista se armó con los criterios que ya aplicamos a la spec de
ejemplo de vacaciones y a una simulación completa con datos ficticios.

## 10. Pendientes

| Pendiente | Responsable | Fecha |
| --- | --- | --- |
| ~~Definir el módulo de DCA-172 para la prueba~~ Resuelto en DCA-172: Vacantes | Jannette Albino y Luis Fernando Téllez | 2026-12-07 |
| ~~Correr la prueba y llenar la sección 9~~ Hecho, provisional: «Mover de etapa» y «Vacantes» sobre el paquete 1.3.0 | José Manuel Vargas | 2026-12-07 |
| Repetir las dos pruebas («Mover de etapa» y «Vacantes») contra la fuente de verdad congelada de DCA-172 (`mi-proyecto`, etiqueta `fuente-verdad-2026-12-07`) | José Manuel Vargas; la fuente la entregan Jannette Albino y Luis Fernando Téllez | [POR DEFINIR] |
| Confirmar C-BE-01 con Rolando: ¿habla del actor IA o de roles humanos distintos? | José Manuel Vargas con Rolando Sánchez | [POR DEFINIR] |
| Conseguir el schema v1.1 compartido y confirmar contra él las claves de la sección 3 | José Manuel Vargas; el schema, Jannette Albino | [POR DEFINIR] |
| Definir las severidades [POR DEFINIR] de CB-54 a CB-61, CB-65, CB-66 y el resto de CB-62, y confirmar la unión de severidades de CB-62 | José Manuel Vargas | [POR DEFINIR] |
| Acordar con la pieza de IA (DCA-175) la división del agente de la sección 2 | José Manuel Vargas con Rolando Sánchez e Iván Castro | 2026-12-07 |
| Co-dueño de back del schema y del Validador | [POR DEFINIR] | [POR DEFINIR] |
| Ofrecer el banco de specs rotas a propósito para medir al Validador y al Revisor | José Manuel Vargas | [POR DEFINIR] |
| Discutir en la sesión FE + BE: sección 8, QA como consumidor de la spec y cómo entra un cambio después de aprobar | Jannette Albino | [POR DEFINIR] |

## 11. Referencias

- «Specs compartidas FE + BE: estructura y razones», Jannette Albino, 30-nov-2026.
- Plantilla común de la carpeta de lineamientos (DCA-170).
- Schema extendido de la spec, su ejemplo de vacaciones y la lista de criterios de huecos (adjuntos a esta pieza).
- Pruebas de la sección 9: `02-back-prueba-mover-etapa.md` y `02-back-prueba-vacantes.md` (adjuntas a esta pieza).
- Pieza de front y su prueba sobre «Mover de etapa» (DCA-171), de donde salen H-FE-03 y H-FE-04.
- Ticket DCA-166 (POC de agentes) en Jira.
- RFC 9457, Problem Details for HTTP APIs (formato de errores en la interpretación de back).
