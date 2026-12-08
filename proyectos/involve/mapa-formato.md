# Mapa de formato · Involve · Paquete TAMA Specs (método V2.4)

Involve no usa la spec canónica: entrega un **paquete de 72 subsecciones** organizado por disciplina. El mismo flujo (por ejemplo, «mover candidato de etapa») queda repartido entre pantallas, historias, estados, reglas y casos de prueba. Este mapa dice dónde buscar cada concepto que piden los lineamientos.

Los archivos se llaman `<n>_<m>-<título>.md` (por ejemplo, `6_4-reglas-de-negocio.md` es la subsección 6.4). La asignación de cada subsección a un agente está en `proyecto.json` (`manifiesto.asignacion`).

## Concepto → subsecciones

| Concepto (clave del schema 1.1) | Dónde está en el paquete | Notas |
| --- | --- | --- |
| Producto, objetivo, alcance (`producto`) | 00 (documento maestro), 2.0, 2.1, 2.3, 2.4 | Los cortes de entrega están en 2.4; la puerta de salida del primer corte en 2.3 |
| Glosario (`glosario`) | 6.15 | |
| Actores y permisos (`actores`) | 00 §2 (catálogo cerrado `ROL-xx`), 1.4, 6.3 | 6.3 es la matriz detallada; 1.4 trae lo que ve cada rol por pantalla |
| Información que se maneja (`entidades`, campos, límites) | 3.1 a 3.4 | 3.4 es el esquema de datos; 3.3 catálogos maestros |
| Datos sensibles, retención, auditoría | 6.12, 6.13, 6.14 | Legal y gobierno de datos |
| Estados y transiciones (`estados`, `transiciones`, `prohibidas`) | 6.2, 1.4 | 6.2 es la máquina de estados; 1.4 los estados por pantalla |
| Reglas de negocio (`reglas`) | 6.4 (`RN-xx`), 4.3 | Cifras en los parámetros maestros `PM-xx` del documento 00 |
| Cálculos e indicadores | 4.1, 4.2, 4.6 | 4.6 es el Excel de control |
| Planes, precios, créditos (`dinero`) | 4.4 | Los precios oficiales salen de la Base (PM-xx) |
| Pantallas (propuesta `pantallas[]` de v1.2) | 1.1 (mapa `INV-P-xx`), 1.2 (funcionalidades `INV-F-xxx`), 1.3, 6.10 | 6.10 es la especificación de pantalla |
| Diseño, accesibilidad, móvil, tema | 1.5 | |
| Flujos de punta a punta (`flujos`) | 2.8 (casos de uso), 6.1 (contratos entre módulos) | |
| Casos especiales y mensajes (`casosEspeciales`) | 1.4 (textos estándar de error, vacío, sin permiso), 6.10, 6.9 | |
| Historias y criterios de aceptación (`criteriosAceptacion`) | 2.7 (`INV-xxx`) | Más de un millón de caracteres: lo lee el lector por bloques |
| Pruebas | 5.1 a 5.8, 5.9 (`CP-xxxx`), 6.7 | 5.9 pasa del millón de caracteres: lo lee el lector |
| Agentes de IA | 1.6, 1.6a, 6.5 | 1.6a son las respuestas validadas que usa el agente |
| Terceros e integraciones (`flujos[].integraciones`) | 6.8, 2.17 | Se cruzan con `proveedores.md` (`PRV-xx`) |
| Requisitos de sistema y nube | 6.6, 2.12, 4.5 | |
| Supuestos y preguntas abiertas (`supuestos`, `preguntasAbiertas`) | 0.2 (`DP-xx`) | Un escenario que depende de un `DP-xx` abierto se cita a él |
| Decisiones (`decisiones`) | 00-R (resoluciones del dueño dentro del paquete), 6.16 (control de cambios) | La fuente de verdad del PO está en `fuente-de-verdad/involve/` |
| Gobierno del paquete | 0.0, 0.3, 2.5, 2.6, 2.9 a 2.15, 6.17 a 6.19 | Las lee el juez |
| Prototipo | `prototipo-*/index.html` (ver `proyecto.json`) | Diferencias con el paquete: `tipo: prototipo-vs-spec` |

## Lo que este formato no tiene

Faltas que el validador de la spec canónica reportaría en cada corrida y que no son hallazgos de *esta* spec, sino del formato:
- No hay encabezado YAML ni `rondasConPO`: la ronda la confirma Producto.
- No hay sección de pantallas con estados por pantalla al estilo `pantallas[]`: se arma desde 1.1, 1.4 y 6.10.

El juez las menciona una vez en el alcance; no las repite como hallazgo en cada corrida.

## Fuente de verdad de Involve

Jerarquía (de `proyecto.json`): resoluciones del dueño (`Q-xxx`, `EQ-xxx`, `D-xxx`) > documento maestro (`PM-xx`, `ROL-xx`) > catálogo de proveedores (`PRV-xx`) > fichas (`KB-xxxxxxxx`) > prototipo.
