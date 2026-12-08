# Plan de pruebas

Cada prueba responde una pregunta. Si una falla, se corrige antes de pasar a la siguiente.

| # | Prueba | Pregunta que responde | Insumos | Quién corre el revisor | Cuándo |
| --- | --- | --- | --- | --- | --- |
| 0 | **Validador sin IA** | ¿La estructura y los IDs se revisan solos, sin falsos positivos? | `spec-canonica/ejemplo-spec.md` + versión con defectos sembrados | Script `revisor-specs/validar.py` | ✅ Hecha (lun 7) |
| 1 | **Calibración front** | ¿El especialista de front llega a lo mismo que la revisión manual? | `ejemplo-spec.md` | Sesión nueva de Claude | Lun 7 |
| 2 | **Specs compartidas** | ¿El revisor completo da hallazgos útiles en specs reales, y cuántos son falsos positivos? | `insumos/specs-compartidas/` | Sesión nueva de Claude | Lun 7 |
| 3 | **Ensayo oficial (v1)** | ¿Encuentra las 263 correcciones? | `insumos/involve-congelada/paquete-1.2.0/` + `_clave/hallazgos-po-1.2.0.json` | Sesión nueva de Claude | ✅ Mar 8: 51.9 % (no pasa) |
| 3b | **Vuelta sobre 1.3.0** | ¿Qué sigue abierto en la versión corregida? | `paquete-1.3.0/` | Sesión nueva | ✅ Mar 8: 121 hallazgos |
| 5 | **Ensayo v2** | ¿Los agentes nuevos (cobertura por manifiesto, resoluciones, escenarios, lector) suben el porcentaje, y en cuánto tiempo? | Mismos de la 3 | Sesión nueva con Opus · alto | Siguiente |
| 4 | **Redactor de punta a punta** | ¿Redactor + revisor llegan a la firma en máximo 3 rondas? | Un caso de negocio en texto libre | Sesión nueva de Claude | Después de la entrega |

**Regla:** el revisor siempre corre en una **sesión nueva** que no haya visto las respuestas esperadas. La comparación contra lo esperado se hace aparte, para que el revisor no se califique a sí mismo.

## Prueba 0 · Validador (hecha)
- Ejemplo limpio: 0 hallazgos.
- Ejemplo con 4 defectos sembrados (mensaje faltante, cambio permitido y prohibido a la vez, «Por definir» sin responsable, criterio copiado de otro flujo): encontró los 4.
- JSON de vacaciones contra `spec.schema.json`: válido.

## Prueba 1 · Calibración front
Resultado esperado (revisión manual del 4-dic, en `lineamientos/01-front.md` sección 9):
- Cumple: CF-02, 03, 04, 05, 06, 10
- A medias: CF-11, 18, 19
- Falla: CF-01, 07, 09, 12, 13, 16 (no hay sección de pantallas)
- No aplica: CF-14, 15, 17, 20

Aprobada si coincide en al menos 16 de 19.

## Prueba 2 · Specs compartidas
1. Pasar cada spec por `validar.py`.
2. Correr el revisor completo.
3. Marcar cada hallazgo: **útil**, **útil pero mal clasificado** o **falso positivo**.
4. Ajustar listas de comprobación con lo aprendido antes del ensayo.

## Prueba 3 · Ensayo oficial (v1, 8-dic)
- Resultado: 66 encontradas, 73 parciales, 129 no encontradas de 268 (**51.9 %** contra 80 % pedido). De las 65 que bloquean la versión, 12 encontradas y 20 parciales.
- Causas de lo no encontrado: no se leyeron todas las subsecciones (2.3, 2.4, 0.0, 0.3, 6.16; 2.7 y 5.9 solo por búsqueda); faltaban escenarios «qué pasa si»; las respuestas del dueño aplicadas a medias no se cotejaban una por una; faltó el prototipo 1.2.0.
- Reporte y comparación: `ensayo/corridas/2026-12-08-involve-1.2.0/` y la vuelta sobre 1.3.0 en `ensayo/corridas/2026-12-08-involve-1.3.0/` (en la carpeta de trabajo; no se versionan).

## Prueba 5 · Ensayo v2
Qué cambia contra la v1 (rama `v2-agentes-generales`):
1. **Cobertura por manifiesto:** el juez reparte 120 unidades; `cobertura.py` impide firmar si falta una.
2. **Lector (Haiku)** para 2.7 y 5.9: fichas por bloque en lugar de búsquedas.
3. **Verificador de resoluciones (Sonnet, lotes de 12)**: las 174 resoluciones, una por una.
4. **Escenarios (Opus)**: once familias de «qué pasa si» por estado, flujo y regla.
5. **Contrato único** en el formato del PO, validado por script, con destino `po`, `correccion` o `tecnico`.
6. **Aislamiento:** las respuestas esperadas y corridas anteriores no se pueden leer.

Cómo correrlo:
1. Sesión nueva de Claude Code en la carpeta de trabajo, con Opus y esfuerzo alto.
2. «Revisa la spec `ensayo/insumos/involve-congelada/paquete-1.2.0` del producto `involve` con el revisor de specs. Expediente: `ensayo/expediente-involve-1.2.0.md`. Corrida: `2026-12-xx-involve-1.2.0-v2`.»
3. Al terminar, mover `corridas/<id>/` a `ensayo/corridas/`.
4. Otra sesión abierta en `ensayo/`: `spec-comparador` contra `_clave/hallazgos-po-1.2.0.json` (excluir INV110-Q-196, INV110-Q-211 y EQ-090, que ya no se corrigen).
5. `python scripts/metricas.py ...` y registrar aquí: porcentaje por partición, por prioridad, tiempo y tokens por agente (comparar contra la v1: cuatro especialistas en Opus, 22 a 28 minutos y 1.6 millones de tokens).

Criterio: ≥ 80 % (encontradas + parciales) en **medir** y 100 % de las que bloquean la versión. Confirmarlo con Jesús.
