# Ensayo · martes 8-dic, mañana

**Objetivo:** comprobar que el revisor encuentra las correcciones que ya encontraron el Product Owner y el equipo sobre la versión congelada de Involve. Si no las encuentra, la carpeta no se entrega.

## Insumos
- Versión congelada de la spec de Involve (la misma sobre la que se hicieron las 263 correcciones).
- Lista de las 263 correcciones con: ID, área, descripción y ubicación en la spec.
- Expediente de Involve llenado con `expediente/_plantilla-expediente.md`.

## Pasos
1. Correr el revisor completo sobre la versión congelada. Guardar el reporte en `ensayo/reporte-revisor.md`.
2. Pasar las 263 correcciones a `ensayo/comparacion.md`, una por renglón.
3. Por cada corrección, buscar si el revisor la encontró y marcar:
   - **Encontrada:** mismo problema, misma ubicación.
   - **Parcial:** el revisor señala la zona pero no el problema concreto.
   - **No encontrada.**
4. Por cada hallazgo del revisor que no está en las 263, marcar: **Válido nuevo** o **Falso positivo**.
5. Para cada «No encontrada», anotar la causa:
   - Falta el criterio en la lista de comprobación → ajustar lineamientos.
   - El criterio existe pero el especialista no lo aplicó → ajustar el agente.
   - No es detectable leyendo la spec (requiere probar el prototipo) → fuera de alcance, documentar.
6. Llenar el resumen.

## Criterio para entregar
_Acordar con Jesús antes del ensayo._ Propuesta:
- Encontradas + parciales ≥ 80 % del total, y
- 100 % de las que el PO y el equipo marcaron como bloqueantes, y
- Falsos positivos ≤ 20 % de los hallazgos del revisor.

## Resumen (para la Definición de terminado)
| Métrica | Valor |
|---|---|
| Correcciones de referencia | 263 |
| Encontradas | |
| Parciales | |
| No encontradas | |
| Válidos nuevos | |
| Falsos positivos | |
| ¿Pasa? | |

Causas principales de lo no encontrado:
-
