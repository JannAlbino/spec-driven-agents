---
proyecto: Vacaciones
version: 3
estado: borrador
responsable: Responsable de negocio
fecha: 2026-12-04
rondasConPO: 1
---

# Spec – Vacaciones

## 1. Producto

| Campo | Respuesta |
| --- | --- |
| Problema que resuelve | Las solicitudes de vacaciones se piden por correo y se pierden; no hay registro de quién aprobó. |
| Para quién es | Colaboradores y sus jefes directos |
| Resultado esperado | El colaborador solicita, el jefe aprueba o rechaza y ambos ven el estado en todo momento. |
| Incluye esta versión | Solicitar; Aprobar; Rechazar; Cancelar; Consultar historial propio |
| No incluye | Cálculo de saldo por antigüedad; Reportes para RH |
| Dinero (moneda, redondeo, impuestos) | No aplica |
| Responsable de negocio | Responsable de negocio |

## 2. Glosario

| Término | Definición | No usar |
| --- | --- | --- |
| Solicitud | Petición de días de vacaciones de un colaborador | ticket, petición |
| Jefe directo | Persona a la que reporta el colaborador y que aprueba sus solicitudes | supervisor, líder |

## 3. Actores

| ID | Actor | Qué puede hacer | Qué NO puede ver ni hacer | Qué ve según empresa, área o equipo |
| --- | --- | --- | --- | --- |
| A01 | Colaborador | Solicitar; Cancelar sus solicitudes enviadas; Ver su historial | Ver solicitudes de otros | Solo sus propias solicitudes, dentro de su empresa |
| A02 | Jefe directo | Aprobar o rechazar solicitudes de su equipo | Editar fechas; Ver solicitudes de otros equipos | Solo su equipo directo |

## 4. Información que se maneja

### E01 – Solicitud

Descripción: Petición de días de vacaciones de un colaborador.

| Campo | Tipo | Obligatorio | Límites | Sensible | Valores o ejemplo |
| --- | --- | --- | --- | --- | --- |
| Fecha de inicio | fecha | si | zona America/Mexico_City, desde hoy |  | 2026-12-21 |
| Fecha de fin | fecha | si | zona America/Mexico_City |  | 2026-12-31 |
| Comentario | texto | no | long. máx 500 |  |  |
| Motivo de rechazo | texto | condicional (Solo al rechazar) | long. mín 5, long. máx 500 |  |  |

Estados: Enviada (inicial), Aprobada (final), Rechazada (final), Cancelada (final), Vencida (final)

Cambios de estado

| Desde | Hacia | Quién | Condición o plazo | Efectos |
| --- | --- | --- | --- | --- |
| *nuevo* | enviada | A01 |  | Avisos: Ver notificaciones del flujo; Registro: Quién hizo el cambio y cuándo |
| enviada | aprobada | A02 |  | Avisos: Ver notificaciones del flujo; Registro: Quién hizo el cambio y cuándo |
| enviada | rechazada | A02 | Requiere motivo de rechazo | Avisos: Ver notificaciones del flujo; Registro: Quién hizo el cambio y cuándo |
| enviada | cancelada | A01 |  | Avisos: Ver notificaciones del flujo; Registro: Quién hizo el cambio y cuándo |
| enviada | vencida | *tiempo* | Llega la fecha de inicio sin que el jefe responda | En curso: La solicitud deja de aparecer en Pendientes; Avisos: Aviso al colaborador y al jefe; Registro: Vencida por tiempo |

Cambios prohibidos

| Desde | Hacia | Motivo |
| --- | --- | --- |
| aprobada | cancelada | Una vez aprobada solo RH puede revertirla (fuera de esta versión) |
| rechazada | enviada | Para volver a pedir se crea una solicitud nueva |

- Datos que no se repiten: No puede haber dos solicitudes enviadas o aprobadas del mismo colaborador con fechas que se traslapen
- Volumen esperado: Unas 300 solicitudes al mes
- Cuánto se guarda: 5 años; no se borran, solo se cancelan
- Quién cambió qué y cuándo: Sí: quién creó, aprobó, rechazó o canceló, y cuándo
- Datos sensibles: No aplica
- Relación con otros objetos: pertenece-a E02

### E02 – Colaborador

Descripción: Datos mínimos del colaborador que solicita.

| Campo | Tipo | Obligatorio | Límites | Sensible | Valores o ejemplo |
| --- | --- | --- | --- | --- | --- |
| Nombre | texto | si |  |  |  |
| Jefe directo | referencia | si |  |  |  |

Estados: No aplica

Cambios de estado

No aplica

Cambios prohibidos

No aplica

- Datos que no se repiten: No aplica
- Volumen esperado: No aplica
- Cuánto se guarda: No aplica
- Quién cambió qué y cuándo: No aplica
- Datos sensibles: El nombre solo lo ven el propio colaborador y su jefe
- Relación con otros objetos: tiene-muchos E01

## 5. Reglas de negocio

| ID | Regla | Aplica a | Qué pasa si no se cumple |
| --- | --- | --- | --- |
| R01 | Máximo 10 días hábiles seguidos | E01, F01 | No deja enviar y muestra el límite |
| R02 | La fecha de inicio no puede ser anterior a hoy | E01, F01 | No deja enviar |
| R03 | Las fechas de una solicitud no pueden traslaparse con otra enviada o aprobada | E01, F01 | No deja enviar e indica con cuál se traslapa |

## 6. Flujos

### F01 – Solicitar vacaciones

| Campo | Respuesta |
| --- | --- |
| Actor principal | A01 |
| Otros actores | A02 |
| Disparador | Botón Nueva solicitud en Mis solicitudes |
| Objetos que toca | E01 (*nuevo* → enviada) |
| Reglas que aplican | R01, R02, R03 |
| Otros sistemas | No aplica |
| Automático por fecha o tiempo | No aplica |

Camino principal
1. Entra a Mis solicitudes y elige Nueva solicitud
2. Captura fechas y comentario opcional
3. Envía; regresa a Mis solicitudes con aviso de éxito

Caminos alternos
- 3a. Sale sin enviar; no se guarda nada (ver S01)

Casos especiales

| Caso | Qué pasa | Tipo de error | Mensaje al usuario |
| --- | --- | --- | --- |
| Sin registros | Mis solicitudes vacía | — | Aún no tienes solicitudes |
| Información incompleta o inválida | Fechas incompletas o fuera de R01, R02 o R03 | Validación | Revisa las fechas: [motivo] |
| Ya lo atendió otra persona | No aplica | | |
| Sin permiso | No aplica | | |
| Fuera de límites | Comentario de más de 500 caracteres | Validación | El comentario puede tener hasta 500 caracteres |
| Doble envío o reintento | Doble clic en Enviar: se crea una sola solicitud | — |  |
| Lo de otra persona o empresa | No aplica | | |
| Un sistema externo no responde | No aplica | | |
| Falla a medias en varios pasos | No aplica | | |
| Pasa algo automático sin usuario | No aplica | | |

Cierre
- Qué ve el actor principal: La solicitud aparece en su lista como Enviada
- Qué ven los demás actores: A02 la ve en Pendientes
- Notificaciones: A02 por correo y app: Nueva solicitud por revisar

Criterios de aceptación

| ID | Dado | Cuando | Entonces |
| --- | --- | --- | --- |
| F01-CA1 | un colaborador sin solicitudes que se traslapen | envía fechas válidas de hasta 10 días hábiles | la solicitud queda Enviada y su jefe recibe aviso |
| F01-CA2 | un colaborador | pide más de 10 días hábiles seguidos | no puede enviar y ve el límite |
| F01-CA3 | una solicitud enviada del 21 al 31 | pide otra del 30 al 2 | no puede enviar y ve con cuál se traslapa |

### F02 – Aprobar o rechazar solicitud

| Campo | Respuesta |
| --- | --- |
| Actor principal | A02 |
| Otros actores | A01 |
| Disparador | Notificación o entrar a Pendientes |
| Objetos que toca | E01 (enviada → aprobada) (enviada → rechazada) |
| Reglas que aplican | No aplica |
| Otros sistemas | No aplica |
| Automático por fecha o tiempo | Vencimiento automático al llegar la fecha de inicio |

Camino principal
1. Ve la lista de pendientes de su equipo
2. Abre el detalle
3. Aprueba; regresa a la lista con aviso

Caminos alternos
- 3a. Rechaza y captura motivo obligatorio

Casos especiales

| Caso | Qué pasa | Tipo de error | Mensaje al usuario |
| --- | --- | --- | --- |
| Sin registros | Lista de pendientes vacía | — | No tienes solicitudes por revisar |
| Información incompleta o inválida | Rechazar sin motivo | Validación | Escribe el motivo del rechazo |
| Ya lo atendió otra persona | Otro jefe o la misma persona ya la atendió | Conflicto | Esta solicitud ya fue atendida. Actualizamos la lista. |
| Sin permiso | Quien no es jefe no ve Pendientes | Sin permiso | No tienes acceso a esta sección |
| Fuera de límites | Motivo de menos de 5 o más de 500 caracteres | Validación | El motivo debe tener entre 5 y 500 caracteres |
| Doble envío o reintento | Aprobar dos veces la misma solicitud no cambia nada la segunda vez | — |  |
| Lo de otra persona o empresa | Un jefe intenta abrir la solicitud de alguien fuera de su equipo o de otra empresa | No existe | No encontramos esta solicitud |
| Un sistema externo no responde | No aplica | | |
| Falla a medias en varios pasos | No aplica | | |
| Pasa algo automático sin usuario | La solicitud vence si llega la fecha de inicio sin respuesta (ver E01) | — |  |
| Otro | A01 canceló mientras se revisaba | Conflicto | El colaborador canceló esta solicitud |

Cierre
- Qué ve el actor principal: La lista sin esa solicitud
- Qué ven los demás actores: A01 ve el nuevo estado y, si fue rechazada, el motivo
- Notificaciones: A01 por correo y app: Resultado de su solicitud

Criterios de aceptación

| ID | Dado | Cuando | Entonces |
| --- | --- | --- | --- |
| F02-CA1 | una solicitud Enviada de su equipo | el jefe la aprueba | queda Aprobada y el colaborador recibe aviso |
| F02-CA2 | una solicitud Enviada | el jefe rechaza sin motivo | no puede continuar |
| F02-CA3 | una solicitud ya atendida por otra persona | el jefe intenta aprobarla | ve el aviso de ya atendida y la lista se actualiza |

### F03 – Cancelar solicitud

| Campo | Respuesta |
| --- | --- |
| Actor principal | A01 |
| Otros actores | A02 |
| Disparador | Botón Cancelar en una solicitud Enviada |
| Objetos que toca | E01 (enviada → cancelada) |
| Reglas que aplican | No aplica |
| Otros sistemas | No aplica |
| Automático por fecha o tiempo | No aplica |

Camino principal
1. Abre una solicitud Enviada
2. Elige Cancelar y confirma

Caminos alternos
- 2a. No confirma; no cambia nada

Casos especiales

| Caso | Qué pasa | Tipo de error | Mensaje al usuario |
| --- | --- | --- | --- |
| Sin registros | No aplica | | |
| Información incompleta o inválida | No aplica | | |
| Ya lo atendió otra persona | El jefe ya la aprobó o rechazó | Conflicto | Ya no se puede cancelar: la solicitud fue atendida |
| Sin permiso | El botón no aparece en solicitudes que no están Enviadas | — |  |
| Fuera de límites | No aplica | | |
| Doble envío o reintento | Cancelar dos veces no cambia nada | — |  |
| Lo de otra persona o empresa | Intentar cancelar la solicitud de otra persona | No existe | No encontramos esta solicitud |
| Un sistema externo no responde | No aplica | | |
| Falla a medias en varios pasos | No aplica | | |
| Pasa algo automático sin usuario | No aplica | | |

Cierre
- Qué ve el actor principal: La solicitud como Cancelada
- Qué ven los demás actores: Desaparece de Pendientes de A02
- Notificaciones: A02 por app: Solicitud cancelada

Criterios de aceptación

| ID | Dado | Cuando | Entonces |
| --- | --- | --- | --- |
| F03-CA1 | una solicitud Enviada propia | el colaborador cancela y confirma | queda Cancelada y desaparece de Pendientes del jefe |

## 7. Calidad

| Aspecto | Valor |
| --- | --- |
| Tiempo de respuesta | Por definir: PO con BE (2026-12-11) |
| Volumen | Unas 300 solicitudes al mes; picos en diciembre |
| Disponibilidad | Por definir: PO (2026-12-11) |

## 8. Referencias

| ID | Referencia (archivo o link) | Qué tomar de ella | Relacionada con |
| --- | --- | --- | --- |
| REF01 | referencias/formato-vacaciones-actual.xlsx | Los campos que hoy se capturan | E01 |

## Supuestos

| ID | Supuesto | Relacionado con | Aceptado por |
| --- | --- | --- | --- |
| S01 | Si el colaborador sale sin enviar, no se guarda borrador | F01 | Responsable de negocio |

## Preguntas abiertas

| ID | Pregunta | Relacionada con | Quién responde |
| --- | --- | --- | --- |

## Decisiones

| ID | Origen | Decisión | Firme o provisional | Mientras tanto | Reemplaza | Decidió | Fecha |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D01 | H01 | El límite se mantiene en 10 días hábiles | firme |  |  | PO | 2026-12-03 |
| D02 | H02 | Las solicitudes vencen al llegar la fecha de inicio sin respuesta | provisional | Se construye el estado Vencida; el aviso al jefe queda pendiente de confirmar |  | PO | 2026-12-04 |

## Checklist

- [x] Ninguna sección está en blanco
- [x] Cada estado tiene al menos un cambio de estado que lleva a él
- [x] Ningún cambio de estado aparece como permitido y prohibido a la vez
- [x] Cada actor aparece en algún flujo o se indica que no participa
- [x] Cada regla está ligada a un flujo u objeto
- [x] Cada flujo tiene alternos, todos los casos especiales, cierre y criterios de aceptación validados
- [x] Cada caso especial con error dice qué mensaje ve el usuario
- [x] Los datos tienen límites con número o están "Por definir" con responsable y fecha
- [x] Cada término se usa con un solo nombre, el del glosario
- [x] Cada "Por definir" tiene responsable y fecha
- [x] No hay contradicciones entre secciones
- [x] Todo lo registrado lo dijo o confirmó el usuario
