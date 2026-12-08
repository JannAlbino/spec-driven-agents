# AI and cross-functional classification — canonical spec extension proposal

Version 1.3.1 · Draft for FE + BE + QA + AI schema 1.2 discussion. Compared directly with the received [canonical schema 1.1](../../references/organizational/spec-reviewer/dca-170/schemas/spec.schema.json) and [updated QA guidelines](../../references/organizational/spec-reviewer/dca-170/guidelines/lineamientos-qa.md). The root has 14 required properties, `additionalProperties: false`, and no `ia` or `clasificacionProyecto`. This is not a patch or an approved schema. Business requirements remain in existing fields whenever sufficient; new keys below add missing relationships or structured semantics. No duplicate specification of behavior. See [mapping by check](ai-canonical-schema-mapping.md).

| Proposal | Reason / existing coverage | Suggested keys (not in 1.1) |
| --- | --- | --- |
| IA-P1. Inventario y relaciones de capacidades | No hay `ia[]` ni IDs de capacidad; reutilizar propósito de producto, actores, entidades y flujos sin copiar sus reglas o contratos. | `ia[]{id,tipo,proposito,actores,flujos,entradas,salidas}` (referencias a IDs/campos existentes) |
| IA-P2. Alcance agéntico y herramientas | Falta vincular operaciones, autonomía y restricciones propias de cada agente; confirmaciones y prohibiciones funcionales se expresan una vez en reglas/flujos. | `ia[].autonomia`, `herramientas[]`, `reglasRef[]`, `confirmaciones[]` (referencias a flujo/regla/actor; no duplicar permisos ni P6) |
| IA-P3. Datos, fuentes y contexto de IA | El schema ya contempla datos sensibles, retención, alcance y referencias; falta su relación por capacidad, destinatario de modelo, finalidad y contexto entre interacciones. | `ia[].datos`, `fuentes`, `contexto` (referencias a entidad/campo/regla/REF; solo restricciones adicionales) |
| IA-P4. Requisitos de modelo y traza | Auditoría general y efectos de transición ya existen; falta vincular modelo/versión, ejecución, herramientas, resultado y confirmante. | `ia[].modelo`, `ia[].trazabilidad` (requisitos funcionales, no formato de logs) |
| IA-P5 / QA P10. Evaluación compartida | No existe evaluación estructurada por salida IA; una sola estructura acordada con QA. | `ia[].evaluacion{rubrica, umbral, corridas, casosDorados[]}` |
| IA-P6. Clasificación transversal | No existe estructura que vincule caracterización, obligaciones, perfiles y decisión autorizada. Aplica también sin IA. | `clasificacionProyecto{respuestas,requisitos,evaluacionPerfiles,perfil,estadoDecision,justificacion,aprobacion}` o referencia al resultado independiente |
| IA-P7. Transparencia específica de IA | Reglas y flujos ya pueden expresar la conducta y el texto; falta asociación inequívoca de obligaciones y limitaciones de IA por capacidad cuando aplica. | `ia[].transparencia` (referencias a reglas, flujos, decisiones y obligaciones aplicables) |

## Reuse and coordination

- Existing `actores[].puede`, `noPuede`, `alcance` and `reglas[]` cover general authorizations; `flujos[].pasos`, `alternos`, `casosEspeciales`, `cierre`, `integraciones`, `programado` cover behavior, exceptions and automation. Reference them instead of adding `ia[].comportamiento`, `degradacion` or duplicate `disparadores` / `intervencion` definitions.
- `entidades[].campos`, `datosSensibles`, `retencion`, `auditoria`, `transiciones`, `prohibidas`, `transiciones[].efectos` cover data and state; retain IA-P3/P4 for model-facing restrictions and AI execution trace only. Backend contracts, identity/token mechanisms and logging storage belong to Design.
- `calidad.tiempoRespuesta`, `volumen`, `disponibilidad` already exist. `preguntasAbiertas[].responsable` and `decisiones[].{firmeza,mientrasTanto,reemplaza}` already exist. `$defs.pendiente` encodes no-aplica or por-definir with responsible/date; tracked is not resolved. No parallel decision registry.
- QA withdrew P1/P5/P11; narrowed P3 (structured transition deadline), P4 (data effect), P9 (`calidad.idioma`); P2 decision table, P6 intervention, P7 test enablers and P8 dependency register remain QA proposals. Reference P6 and P8 rather than duplicate them. P10 is agreed between AI and QA, not an approved 1.2 feature. One structure: `ia[].evaluacion{rubrica, umbral, corridas, casosDorados[]}`. QA owns evaluation; AI supplies behavior.

## Illustrative future structure (not valid against 1.1)

```yaml
ia:
  - id: AG01 # proposed family, not an existing canonical ID
    tipo: agente
    proposito: Preparar una solicitud
    flujos: [F02] # example only; actual ID must exist
    actores: [A01]
    reglasRef: [R01]
    evaluacion:
      rubrica: "Illustrative rubric"
      umbral: "Illustrative threshold to be agreed"
      corridas: 5 # illustration, not a standard
      casosDorados: [] # structure illustration, not evidence of coverage
clasificacionProyecto:
  estadoDecision: pendiente
```

## Approval and migration

1. Agree exact field names, IDs, types/cardinality, references and conditional applicability with schema owners. Preserve canonical IDs, external camelCase and source provenance. Do not require agent fields for non-agent AI or IA fields for projects without IA.
2. Preserve optional `ref` for specialist tracking. The canonical `HNN` format differs from `H-IA-NN`; judge mapping is still pending. Do not write specialist IDs in canonical fields restricted to HNN.
3. Agree generator and semantic validator changes, migrations and compatibility; test no-AI, extraction and agent examples before release. No edits to received 1.1. No compatibility or approval claimed.
4. Classification remains an independent cross-functional result; its proposed wrapper is [separate](../../schemas/project-classification-result.schema.json). The specialist output contract is also separate from the product schema.
