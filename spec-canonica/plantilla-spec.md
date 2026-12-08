---
proyecto: [nombre]
version: 1
estado: borrador
responsable: [nombre de negocio]
fecha: AAAA-MM-DD
rondasConPO: 0
---

# Spec – [nombre]

## 1. Producto

| Campo | Respuesta |
| --- | --- |
| Problema que resuelve | [ ] |
| Para quién es | [ ] |
| Resultado esperado | [ ] |
| Incluye esta versión | [ ] |
| No incluye | [ ] |
| Dinero (moneda, redondeo, impuestos) | [Moneda, redondeo, impuestos, o No aplica] |
| Responsable de negocio | [nombre de negocio] |

## 2. Glosario

| Término | Definición | No usar |
| --- | --- | --- |
| [ ] | [ ] | [sinónimos que no se usan] |

## 3. Actores

| ID | Actor | Qué puede hacer | Qué NO puede ver ni hacer | Qué ve según empresa, área o equipo |
| --- | --- | --- | --- | --- |
| A01 | [ ] | [ ] | [ ] | [ ] |

## 4. Información que se maneja

### E01 – [Nombre del objeto]

Descripción: [ ]

| Campo | Tipo | Obligatorio | Límites | Sensible | Valores o ejemplo |
| --- | --- | --- | --- | --- | --- |
| [ ] | [Texto / Número / Fecha / Lista / Archivo / Sí-No / Referencia] | [Sí / No / Condicional] | [Longitud, mínimo y máximo, formato, tamaño, zona horaria] | [Sí / No] | [ ] |

Estados: [Estado] (inicial), [Estado] (final)

Cambios de estado

| Desde | Hacia | Quién | Condición o plazo | Efectos |
| --- | --- | --- | --- | --- |
| [estado o *nuevo*] | [estado] | [A0X o *tiempo*] | [plazo si es por tiempo] | En curso: [ ]; Avisos: [ ]; Registro: [ ] |

Cambios prohibidos

| Desde | Hacia | Motivo |
| --- | --- | --- |
| [estado] | [estado] | [ ] |

- Datos que no se repiten: [Datos que no se repiten, o No aplica]
- Volumen esperado: [ ]
- Cuánto se guarda: [Cuánto se guarda y si se borra]
- Quién cambió qué y cuándo: [¿Se necesita saber quién cambió qué?]
- Datos sensibles: [Cuáles y quién puede verlos, o No aplica]
- Relación con otros objetos: [Ej. pertenece a E02]

## 5. Reglas de negocio

| ID | Regla | Aplica a | Qué pasa si no se cumple |
| --- | --- | --- | --- |
| R01 | [ ] | [E0X, F0X] | [Mensaje o bloqueo] |

## 6. Flujos

### F01 – [Nombre del proceso]

| Campo | Respuesta |
| --- | --- |
| Actor principal | [A0X] |
| Otros actores | [A0X, o No aplica] |
| Disparador | [ ] |
| Objetos que toca | [E0X: estado → estado] |
| Reglas que aplican | [R0X] |
| Otros sistemas | [Capacidad e ID del catálogo de proveedores (por ejemplo, Correo transaccional · PRV-01), otro sistema, o No aplica] |
| Automático por fecha o tiempo | [Algo automático, o No aplica] |

Camino principal
1. [ ]
2. [ ]

Caminos alternos
- [3a]. [ ]

Casos especiales

| Caso | Qué pasa | Tipo de error | Mensaje al usuario |
| --- | --- | --- | --- |
| Sin registros | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Información incompleta o inválida | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Ya lo atendió otra persona | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Sin permiso | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Fuera de límites | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Doble envío o reintento | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Lo de otra persona o empresa | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Un sistema externo no responde | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Falla a medias en varios pasos | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |
| Pasa algo automático sin usuario | [Qué pasa] | [Validación / Sin permiso / No existe / Conflicto / Regla de negocio / No disponible / Ninguna] | [Lo que ve el usuario] |

Cierre
- Qué ve el actor principal: [ ]
- Qué ven los demás actores: [ ]
- Notificaciones: [A quién, por qué medio, o No aplica]

Criterios de aceptación

| ID | Dado | Cuando | Entonces |
| --- | --- | --- | --- |
| F01-CA1 | [ ] | [ ] | [ ] |

## 7. Calidad

| Aspecto | Valor |
| --- | --- |
| Tiempo de respuesta | [ ] |
| Volumen | [ ] |
| Disponibilidad | [ ] |

## 8. Referencias

| ID | Referencia (archivo o link) | Qué tomar de ella | Relacionada con |
| --- | --- | --- | --- |
| REF01 | [ ] | [ ] | [F0X / E0X] |

## Supuestos

| ID | Supuesto | Relacionado con | Aceptado por |
| --- | --- | --- | --- |
| S01 | [ ] | [ ] | [ ] |

## Preguntas abiertas

| ID | Pregunta | Relacionada con | Quién responde |
| --- | --- | --- | --- |
| P01 | [ ] | [ ] | [ ] |

## Decisiones

| ID | Origen | Decisión | Firme o provisional | Mientras tanto | Reemplaza | Decidió | Fecha |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D01 | [P0X / H0X] | [ ] | [firme / provisional] | [si es provisional] | [ID anterior] | [ ] | AAAA-MM-DD |

Reglas de llenado: ninguna sección va vacía. Lo que no aplica se escribe "No aplica"; lo que falta decidir, "Por definir: [quién] ([fecha])". Los cuatro primeros casos especiales siempre se responden; los demás pueden ser "No aplica".

## Checklist

- [ ] Ninguna sección está en blanco
- [ ] Cada estado tiene al menos un cambio de estado que lleva a él
- [ ] Ningún cambio de estado aparece como permitido y prohibido a la vez
- [ ] Cada actor aparece en algún flujo o se indica que no participa
- [ ] Cada regla está ligada a un flujo u objeto
- [ ] Cada flujo tiene alternos, todos los casos especiales, cierre y criterios de aceptación validados
- [ ] Cada caso especial con error dice qué mensaje ve el usuario
- [ ] Los datos tienen límites con número o están "Por definir" con responsable y fecha
- [ ] Cada término se usa con un solo nombre, el del glosario
- [ ] Cada "Por definir" tiene responsable y fecha
- [ ] No hay contradicciones entre secciones
- [ ] Todo lo registrado lo dijo o confirmó el usuario
