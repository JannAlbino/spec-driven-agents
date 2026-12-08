---
pieza: front
ticket: DCA-171
responsable: Jannette Albino
colaboran: []
alimenta_a: especialista de front del revisor de specs
version: 1.1
estado: borrador
actualizado: 2026-12-07
schema_spec: "1.1"
---

# Lineamientos de front para la spec

## 1. Para qué es

El especialista de front revisa que una spec diga todo lo que una pantalla necesita para construirse sin adivinar: qué se muestra, a quién, en qué estados, cómo se ve en móvil y qué mensaje aparece cuando algo falla. También revisa que la historia llegue de forma que el prototipo sirva como base del front y no haya que reconstruirlo.

## 2. Alcance

| Revisa | No revisa (lo ve otro especialista) |
| --- | --- |
| Pantallas y navegación que salen de cada flujo | Reglas que valida el servidor, códigos HTTP, modelo de datos (back) |
| Estados por pantalla: normal, cargando, vacío, error, sin permiso, conflicto | Que cada criterio tenga su prueba (QA) |
| Vista móvil, tema y uso del design system | Comportamiento de agentes de IA (IA) |
| Mensajes, validaciones y formatos que ve el usuario | Matriz de permisos del lado servidor (back; front solo cita lo que ve cada rol) |
| Qué ve y puede hacer cada rol en pantalla | |
| Que el prototipo y la spec digan lo mismo | |

Temas compartidos: los límites de los campos y los mensajes de error los revisa front (que existan y se vean igual en pantalla) y back (que el servidor los aplique). Si faltan, el hallazgo lo levanta front una sola vez y back lo cita.

## 3. Qué tiene que traer la spec

| Necesito | Dónde va en la spec (schema 1.1) | Ejemplo |
| --- | --- | --- |
| Qué ve y qué puede hacer cada rol | `actores[].puede`, `noPuede`, `alcance` | A02 ve Pendientes de su equipo; no edita fechas |
| Datos de formularios y listas, con límites | `entidades[].campos[]` con `limites` | Motivo de rechazo: 5 a 500 caracteres |
| Estados del objeto y quién los cambia | `entidades[].estados`, `transiciones` | Enviada, Aprobada, Rechazada, Cancelada, Vencida |
| Pasos que se vuelven pantallas y acciones | `flujos[].pasos`, `alternos` | F02: lista → detalle → aprobar |
| Mensajes de vacío, error, sin permiso y conflicto | `flujos[].casosEspeciales.*.mensaje` | «No tienes solicitudes por revisar» |
| Qué ve cada quien al terminar y qué avisos salen | `flujos[].cierre` | Aviso en la app a A01 |
| Criterios para validar la pantalla | `flujos[].criteriosAceptacion` | F02-CA3 |
| Nombres en pantalla | `glosario` | «Solicitud», no «ticket» |
| Volumen, para decidir paginación y búsqueda | `entidades[].volumenEsperado` | 300 al mes |
| Prototipo o referencia visual | `referencias[]` | REF01, versión congelada |
| Pantallas, comportamiento móvil y tema | **No existe todavía** (ver sección 8) | |

## 4. Lineamientos genéricos

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| LF-01 | Cada pantalla se traza a un flujo y a sus pasos. No hay pantallas sin flujo ni flujos sin pantalla. | Lo que no está en un flujo lo inventa quien construye. | Cada pantalla cita `F0X` y sus pasos; cada flujo tiene al menos una pantalla. |
| LF-02 | Cada pantalla define sus cuatro estados base: normal, cargando, vacío y error. Más sin permiso y conflicto cuando el flujo los tenga. | Son los estados que más se olvidan y los que más reconstruye front. | `sinRegistros`, `sinPermiso`, `yaAtendido`, `sistemaExterno` del flujo tienen descripción y mensaje, o «no aplica». |
| LF-03 | Los mensajes al usuario salen de la spec, no los escribe front. | Si cada equipo escribe su mensaje, el usuario ve textos distintos para el mismo caso. | Cada caso especial con categoría distinta de «ninguna» trae `mensaje`; cada regla trae `siNoSeCumple`. |
| LF-04 | Las validaciones de formulario usan los mismos límites con número que el servidor. | Si front y back validan distinto, el usuario ve un formulario válido que el servidor rechaza. | Cada campo editable tiene `limites` o está «por definir» con responsable y fecha. |
| LF-05 | Lo que cada rol ve y puede hacer está explícito, incluido si una acción no permitida se oculta o se muestra deshabilitada. | Ocultar o deshabilitar cambia la experiencia y lo decide negocio, no front. | `actores[]` cubre cada acción de las pantallas; los casos `sinPermiso` dicen qué ve el usuario. |
| LF-06 | Mobile first: cada pantalla dice qué se prioriza en móvil. | Es regla del equipo; sin esto el prototipo se diseña para escritorio y móvil se rehace. | Por pantalla: qué se muestra primero, qué se oculta o se agrupa, cómo se ve una lista o tabla en móvil. |
| LF-07 | El prototipo y el front solo usan tokens y componentes del design system. Un componente nuevo se declara como nuevo. | Colores o medidas sueltas en el prototipo obligan a rehacerlo. | La referencia visual indica la versión del DS; los componentes que no existen en el DS están listados. |
| LF-08 | Si hay más de un tema (oscuro, por empresa), la spec lo dice. Si no, se usa el tema por defecto del DS. | El tema cambia tokens y contraste en todas las pantallas. | Campo de tema en la spec (sección 8) o «no aplica». |
| LF-09 | Los textos usan el glosario y los formatos de la spec: fecha, hora, zona horaria, número y moneda. | Dos nombres para lo mismo confunden al usuario y a las pruebas. | Términos de pantalla coinciden con `glosario`; campos de fecha traen `zonaHoraria`; `dinero` está lleno si hay montos. |
| LF-10 | Cada acción con efecto (enviar, aprobar, cancelar, eliminar) dice si pide confirmación y qué pasa con doble clic. | Una confirmación de más o de menos cambia el flujo. | `repeticion` del flujo respondido; la confirmación aparece en los pasos o en el alterno («no confirma»). |
| LF-11 | Cada pantalla dice cómo se entra, cómo se sale y qué pasa con cambios sin guardar. | Sin esto hay pantallas sin salida o datos que se pierden. | Pasos y alternos cubren regresar, cancelar y salir sin guardar. |
| LF-12 | Las listas que pueden crecer dicen cómo se buscan, filtran, ordenan y cuántos registros se muestran. | El volumen decide si hace falta paginación o búsqueda. | Si `volumenEsperado` es alto o «por definir», la pantalla de lista trae búsqueda, filtros y orden. |
| LF-13 | El prototipo no decide reglas. Todo campo obligatorio, botón, paso o estado que aparece en el prototipo existe en la spec. | Lo que solo vive en el diseño es una decisión implícita. | Comparar prototipo contra spec; lo que no coincide es hallazgo «decisión implícita». |
| LF-14 | El prototipo se construye con el mismo stack y design system de producción, con datos de ejemplo que salen de los objetos y estados de la spec, incluidos vacío y error. | Así el prototipo es la base del front y no un dibujo que se reconstruye. | La referencia del prototipo indica stack, versión del DS y que muestra cada estado de LF-02. |
| LF-15 | Accesibilidad mínima WCAG 2.1 AA: contraste con tokens del DS, foco visible, etiquetas en controles y mensajes de error ligados a su campo. | Se resuelve en construcción, pero la spec no debe pedir algo que la contradiga. | Ningún requisito visual de la spec rompe contraste o depende solo del color. |

## 5. Lineamientos específicos por producto

### 5.1 Involve

| ID | Lineamiento | Por qué | Cómo se verifica en la spec |
| --- | --- | --- | --- |
| LF-I01 | Stack: Angular con componentes standalone, signals, control flow moderno e `inject()`; PrimeNG para componentes y Bootstrap 5.3 para estilos y retícula. No Tailwind. Kit de prototipado: Angular 21, PrimeNG 21 y Bootstrap 5.3. Falta confirmar si el HUB (hoy Angular 17+) se alinea a esas versiones. | El prototipo debe nacer en el stack de producción. | La referencia del prototipo dice stack y versiones. |
| LF-I02 | Cada pantalla dice a qué microfrontend pertenece (involve·rh, involve·connect, involve·metría, involve·start) y si cruza de uno a otro. | La federación decide rutas, dueños y qué se comparte. | Campo `microfrontend` por pantalla (sección 8). |
| LF-I03 | Tokens del design system de Involve: Genesis 2.0.0 (involve DS, 26 nov 2026), variables `--g2-*`, overrides de Bootstrap y preset de PrimeNG. Modo claro y oscuro con un atributo en la raíz; color por producto. | Una sola fuente de colores, tipografía y espaciado para todos los remotes. | La referencia visual cita la versión de los tokens; no hay valores sueltos. |
| LF-I04 | Multiempresa: la spec dice qué ve un usuario según su empresa, los módulos que tiene habilitados, su plan y su cuota, y qué pasa si la empresa está suspendida o la cuota se agotó. | El shell decide qué módulos y acciones se muestran con esos datos de la sesión. | `actores[].alcance` y casos `accesoAjeno` y `sinPermiso`; propuesta de casos por módulo, plan y cuota en sección 8. |
| LF-I05 | Sesión: la spec dice qué ve el usuario si su sesión expira o le quitan un acceso mientras usa la pantalla. | Back propone que quitar un acceso surta efecto en 5 minutos o menos; front debe saber qué mostrar. | Caso `sinPermiso` cubre «perdió el acceso a mitad del flujo». |
| LF-I06 | Español de México: fechas dd/mm/aaaa, hora de 24 h y zona America/Mexico_City por defecto; moneda MXN cuando haya montos, salvo que la spec diga otra cosa. | Formatos consistentes en todos los módulos. | `zonaHoraria` en fechas, `dinero` lleno si hay montos. |
| LF-I07 | Avisos dentro de la app según `cierre.notificaciones`: la spec dice evento, destinatario y texto; front solo los muestra. | Back propone que los avisos los decida el proceso donde ocurre el evento. | Cada aviso «app» tiene destinatario y motivo; el texto visible está en la spec. |
| LF-I08 | Mobile first es obligatorio en todas las pantallas de Involve. | Regla acordada para prototipos y DS. | LF-06 se aplica sin excepción; una pantalla solo de escritorio se declara y la aprueba el PO. |

## 6. Lista de comprobación del revisor

| ID | Pregunta | Lineamiento | Severidad si falla | Dónde mirar |
| --- | --- | --- | --- | --- |
| CF-01 | ¿Cada flujo tiene al menos una pantalla y cada pantalla cita su flujo y pasos? | LF-01 | Bloqueante | `flujos[].pasos`, pantallas |
| CF-02 | ¿Cada pantalla tiene definido el estado vacío, con un texto que corresponde a esa pantalla (en un detalle, el vacío de detalle)? | LF-02 | Importante | `casosEspeciales.sinRegistros` |
| CF-03 | ¿Cada pantalla tiene definido qué ve el usuario si algo falla o un sistema no responde? | LF-02, LF-03 | Bloqueante | `casosEspeciales.sistemaExterno`, `invalido` |
| CF-04 | ¿Cada caso especial con error trae el mensaje exacto que ve el usuario? | LF-03 | Bloqueante | `casosEspeciales.*.mensaje` |
| CF-05 | ¿Cada campo editable tiene límites con número o «por definir» con responsable y fecha? | LF-04 | Importante | `entidades[].campos[].limites` |
| CF-06 | ¿Está claro qué ve y qué puede hacer cada rol en cada pantalla, si lo no permitido se oculta o se deshabilita, y la matriz de permisos, las pantallas, los criterios y las pruebas dicen lo mismo? | LF-05 | Bloqueante | `actores[]`, `sinPermiso` |
| CF-07 | ¿Cada pantalla dice qué se prioriza en móvil y cómo se ven sus listas o tablas? | LF-06, LF-I08 | Importante | pantallas (sección 8) |
| CF-08 | ¿La referencia visual usa tokens y componentes del DS, con los componentes nuevos listados? | LF-07, LF-I03 | Importante | `referencias[]` |
| CF-09 | ¿Se indica el tema, o «no aplica»? | LF-08 | Menor | tema (sección 8) |
| CF-10 | ¿Los textos de pantalla usan los términos del glosario y los formatos de fecha, zona y moneda? | LF-09, LF-I06 | Menor | `glosario`, `limites.zonaHoraria`, `dinero` |
| CF-11 | ¿Cada acción con efecto dice si pide confirmación y qué pasa con doble clic? | LF-10 | Importante | pasos, alternos, `repeticion` |
| CF-12 | ¿Cada pantalla tiene entrada, salida y qué pasa con cambios sin guardar? | LF-11 | Importante | pasos, alternos |
| CF-13 | ¿Las listas que pueden crecer dicen búsqueda, filtros, orden y tamaño de página? | LF-12 | Importante | `volumenEsperado`, pantallas |
| CF-14 | ¿Todo lo que aparece en el prototipo (campos obligatorios, botones, pasos, estados) está en la spec? | LF-13 | Bloqueante | prototipo contra spec |
| CF-15 | ¿El prototipo está en el stack y DS de producción y muestra los estados de CF-02 y CF-03? | LF-14, LF-I01 | Importante | `referencias[]` |
| CF-16 | ¿Cada pantalla de Involve dice su microfrontend? | LF-I02 | Importante | pantallas (sección 8) |
| CF-17 | ¿Se dice qué ve el usuario según módulos habilitados, plan, cuota o empresa suspendida? | LF-I04 | Importante | `actores[].alcance`, casos especiales |
| CF-18 | ¿Se dice qué pasa si la sesión expira o se pierde un acceso a mitad del flujo? | LF-I05 | Importante | `sinPermiso` |
| CF-19 | ¿Cada aviso dentro de la app tiene destinatario y texto en la spec? | LF-I07 | Menor | `cierre.notificaciones` |
| CF-20 | ¿Algún requisito visual depende solo del color o contradice contraste o foco? | LF-15 | Menor | referencia visual |
| CF-21 | ¿Cada acción que cambia un estado dice desde qué estados se permite, si se puede regresar o deshacer, y qué ve la persona cuando no se puede? | LF-10, LF-13 | Bloqueante | `entidades[].transiciones`, casos especiales |

## 7. Formato del hallazgo

Se usa el formato común de la plantilla (sección 7), con `id` `H-FE-NN` y `comprobacion` `CF-NN`.

Ejemplo:

| Campo | Contenido |
| --- | --- |
| id | H-FE-01 |
| especialista | front |
| comprobacion | CF-04 |
| severidad | Bloqueante |
| ubicacion | F03, caso `yaAtendido` |
| evidencia | El caso dice «aviso y no deja cancelar», pero no trae el texto del aviso. |
| pregunta | ¿Qué mensaje ve el colaborador si intenta cancelar una solicitud que su jefe ya atendió? |

## 8. Propuestas al formato de la spec

Front necesita una sección de pantallas que el schema 1.1 no tiene. Se propone para v1.2, para revisarla en la sesión FE + BE.

| Propuesta | Por qué | Clave sugerida |
| --- | --- | --- |
| Pantallas trazadas a flujos | Hoy front deduce las pantallas de los pasos; dos personas deducen distinto. | `pantallas[]` con `id` (`V01`), `nombre`, `flujos` (`F02` pasos 1–3), `actores`, `muestra` (campos de `E0X`), `acciones` |
| Estados por pantalla | Ligar cada estado a su caso especial y mensaje. | `pantallas[].estados`: `cargando`, `vacio`, `error`, `sinPermiso`, `conflicto` citando el caso del flujo |
| Comportamiento móvil | Regla mobile first. | `pantallas[].movil`: qué se prioriza, qué se oculta, tabla → tarjetas |
| Listas | Búsqueda, filtros, orden y tamaño de página. | `pantallas[].lista` |
| Confirmaciones | Qué acciones piden confirmación y con qué texto. | `pantallas[].acciones[].confirmacion` |
| Ocultar o deshabilitar | Decisión de negocio por acción no permitida. | `pantallas[].acciones[].sinPermiso`: `oculta` o `deshabilitada` |
| Tema | Si hay tema oscuro o por empresa. | `tema` a nivel spec, o «no aplica» |
| Microfrontend (Involve) | Dueño y rutas. | `pantallas[].microfrontend` |
| Plan, módulos y cuota (Involve) | Lo que el shell muestra según la sesión. | caso especial `planOModulo` o regla por actor |

`V01` se usa para pantallas (vistas) porque `P01` ya identifica preguntas abiertas.

## 9. Prueba

| Campo | Contenido |
| --- | --- |
| Qué se probó | «Mover candidato de etapa» de involve·connect® (INV-030 · INV-F-051 · INV-P-22 e INV-P-24), con el paquete TAMA Specs 1.0.2 + 1.1.0 y el artefacto Involve 1.1.0. Es el mismo módulo de DCA-172 y DCA-173 |
| Fecha | 2026-12-07 |
| Hallazgos | 15: 4 bloqueantes, 9 importantes y 2 menores. Se aplicaron CF-01 a CF-20: 4 cumplen, 7 a medias, 8 fallan y 1 no aplica. CF-21 salió de esta prueba |
| Coinciden con las correcciones conocidas | 8 de 9 observaciones FE (26 nov y 1 dic) que tocan este flujo. La que falta (FE-F-03) es de IA. Falta comparar contra las 263 |
| Falsos positivos | Ninguno claro. H-FE-12 (prototipo fuera del stack) es esperado por la regla 13 |
| Ajustes hechos a la lista | CF-02 y CF-06 ajustadas; CF-21 nueva (transiciones visibles: desde dónde, regresar o deshacer, y qué se ve si no se puede) |

Detalle, hallazgos `H-FE-01` a `H-FE-15` y equivalencias con el paquete TAMA: `01-front-prueba-mover-etapa.md`.

Revisión previa, a mano, con el ejemplo de vacaciones (spec v3, ficticia):

- **Cumple:** CF-02, CF-03, CF-04, CF-05, CF-06 y CF-10.
- **A medias:** CF-11 (F02 no dice si aprobar pide confirmación), CF-18 (no cubre perder el acceso a mitad del flujo) y CF-19 (los avisos tienen motivo, pero no el texto que ve el usuario).
- **Falla:** CF-01, CF-07, CF-09, CF-12, CF-13 y CF-16, porque la spec no tiene sección de pantallas. Es la propuesta de la sección 8.
- **No aplica:** CF-14, CF-15, CF-17 y CF-20, porque el ejemplo no tiene prototipo ni es de Involve.

## 10. Pendientes

| Pendiente | Responsable | Fecha |
| --- | --- | --- |
| Llevar al PO las preguntas de los 4 bloqueantes (H-FE-01, H-FE-03, H-FE-04 y H-FE-11) | Jannette Albino | 2026-12-07 |
| Comparar los hallazgos contra la lista de las 263 correcciones en el ensayo | Jannette Albino (DCA-170) | 2026-12-08 |
| Confirmar si el HUB se alinea a Angular 21 y PrimeNG 21 del kit | Jannette Albino | [POR DEFINIR] |
| Confirmar que no hay tema por empresa (1.5 solo define claro, oscuro y color por producto) | PO | [POR DEFINIR] |
| Llevar la sección `pantallas[]` a la sesión FE + BE para v1.2, tomando como base la tabla de 6.10 y 1.4 | Jannette Albino | [fecha de la sesión] |

## 11. Referencias

- Specs compartidas FE + BE: estructura y razones (documento de Claude).
- `spec.schema.json` v1.1, `ejemplo-vacaciones.spec.json` y `CAMBIOS-v1.1.md`.
- Plantilla común de lineamientos (`00-plantilla-comun.md`).
- Prueba con Involve: `01-front-prueba-mover-etapa.md`.
- Paquete TAMA Specs Involve 1.0.2 y 1.1.0, y «Observaciones FE · Artefacto Involve 1.1.0 y Paquete TAMA Specs 1.1.0» (Drive, 1 dic 2026).
