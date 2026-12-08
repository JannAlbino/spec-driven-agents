# Canonical 1.1 evidence routing — AI checks

Version 1.3.1 · Verified against the received [schema](../../references/organizational/spec-reviewer/dca-170/schemas/spec.schema.json). Read with the consolidated guidelines, sections 3 and 8. This is a routing aid, not a new checklist; 68 IDs and semantics unchanged. Grouped path notation abbreviates existing keys. Proposal references are optional future schema enhancements, never valid keys in 1.1. Inspect actual semantic evidence, including inherited rules and versioned references; do not fail a check solely for the absence of a proposed key. QA P2/P3/P4/P6/P8/P9/P10 remain shared or QA-owned; IA does not create duplicate findings. Use the true canonical IDs in `ubicacion` once DCA-172 is supplied; TAMA IDs are preserved for the earlier review.

| Check | Existing 1.1 evidence locations (as applicable) | Remaining proposal / coordination |
| --- | --- | --- |
| CIA-01 | `producto`, `actores[]`, `flujos[].pasos`, `entidades[].campos[]`, `flujos[].cierre` | IA-P1 |
| CIA-02 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-03 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-04 | `flujos[].{pasos,alternos,reglas}`, `flujos[].casosEspeciales.{yaAtendido,sinPermiso,repeticion}`, `reglas[]` | IA-P2; QA P3/P6 |
| CIA-05 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-06 | `producto`, `calidad`, `referencias[]`, `decisiones[]`, `supuestos[]` | IA-P6 (project-level result) |
| CIA-07 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-08 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-09 | `entidades[].{datosSensibles,retencion,campos}`, `actores[].alcance`, `reglas[]`, `referencias[]` | IA-P3; Legal decision |
| CIA-10 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-13 | `producto`, `actores[]`, `flujos[].pasos`, `entidades[].campos[]`, `flujos[].cierre` | IA-P1 |
| CIA-14 | `producto`, `actores[]`, `flujos[].pasos`, `entidades[].campos[]`, `flujos[].cierre` | IA-P1 |
| CIA-15 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-16 | `referencias[].{recurso,queTomar,relacionadaCon}`, `reglas[]`, `decisiones[]`, `flujos[].alternos` | IA-P3/P2 |
| CIA-17 | `entidades[].{datosSensibles,retencion,campos}`, `actores[].alcance`, `reglas[]`, `referencias[]` | IA-P3; Legal decision |
| CIA-18 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-19 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-20 | `flujos[].{pasos,alternos,reglas}`, `flujos[].casosEspeciales.{yaAtendido,sinPermiso,repeticion}`, `reglas[]` | IA-P2; QA P3/P6 |
| CIA-21 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-22 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-23 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-24 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-25 | `calidad`, `reglas[]`, `flujos[].casosEspeciales.limites`, `preguntasAbiertas[]`, `decisiones[]` | IA-P4; QA P8/P9 |
| CIA-26 | `calidad`, `reglas[]`, `flujos[].casosEspeciales.limites`, `preguntasAbiertas[]`, `decisiones[]` | IA-P4; QA P8/P9 |
| CIA-27 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-28 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-29 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-30 | `referencias[].{recurso,queTomar,relacionadaCon}`, `reglas[]`, `decisiones[]`, `flujos[].alternos` | IA-P3/P2 |
| CIA-31 | `flujos[].criteriosAceptacion[]`, `reglas[]` | QA P10 / IA-P5 |
| CIA-32 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-33 | `calidad`, `reglas[]`, `flujos[].casosEspeciales.limites`, `preguntasAbiertas[]`, `decisiones[]` | IA-P4; QA P8/P9 |
| CIA-34 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-35 | `referencias[].{recurso,queTomar,relacionadaCon}`, `reglas[]`, `decisiones[]`, `flujos[].alternos` | IA-P3/P2 |
| CIA-36 | `reglas[]`, `flujos[]`, `referencias[]`, `decisiones[]`, `preguntasAbiertas[]` | No new field |
| CIA-37 | `entidades[].{datosSensibles,retencion,campos}`, `actores[].alcance`, `reglas[]`, `referencias[]` | IA-P3; Legal decision |
| CIA-38 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-39 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-40 | `flujos[].{pasos,alternos,reglas}`, `flujos[].casosEspeciales.{yaAtendido,sinPermiso,repeticion}`, `reglas[]` | IA-P2; QA P3/P6 |
| CIA-41 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-42 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-43 | `entidades[].{datosSensibles,retencion,campos}`, `actores[].alcance`, `reglas[]`, `referencias[]` | IA-P3; Legal decision |
| CIA-44 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-45 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-46 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-47 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-48 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-49 | `referencias[].{recurso,queTomar,relacionadaCon}`, `reglas[]`, `decisiones[]`, `flujos[].alternos` | IA-P3/P2 |
| CIA-50 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-51 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-52 | `calidad`, `reglas[]`, `flujos[].casosEspeciales.limites`, `preguntasAbiertas[]`, `decisiones[]` | IA-P4; QA P8/P9 |
| CIA-53 | `flujos[].{disparador,programado,pasos}`, `flujos[].casosEspeciales.sinUsuario`, `actores[]`, `reglas[]` | IA-P2 |
| CIA-54 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-55 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-56 | `flujos[].{pasos,alternos,criteriosAceptacion}`, `reglas[]`, `decisiones[]` | IA-P7 |
| CIA-57 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-58 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-59 | `referencias[].{recurso,queTomar,relacionadaCon}`, `reglas[]`, `decisiones[]`, `flujos[].alternos` | IA-P3/P2 |
| CIA-60 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-61 | `calidad`, `reglas[]`, `flujos[].casosEspeciales.limites`, `preguntasAbiertas[]`, `decisiones[]` | IA-P4; QA P8/P9 |
| CIA-62 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-63 | `actores[].{puede,noPuede,alcance}`, `flujos[].{actorPrincipal,otrosActores,pasos,integraciones}`, `reglas[]` | IA-P1/P2 |
| CIA-64 | `flujos[].{pasos,alternos,reglas}`, `flujos[].casosEspeciales.{yaAtendido,sinPermiso,repeticion}`, `reglas[]` | IA-P2; QA P3/P6 |
| CIA-65 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |
| CIA-66 | `entidades[].{datosSensibles,retencion,campos}`, `actores[].alcance`, `reglas[]`, `referencias[]` | IA-P3; Legal decision |
| CIA-67 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-68 | `entidades[].auditoria`, `entidades[].transiciones[].efectos.registro`, `reglas[]` | IA-P4 |
| CIA-69 | `flujos[].{pasos,alternos,casosEspeciales,cierre,criteriosAceptacion}`, `reglas[]`, `entidades[].{transiciones,prohibidas}` | Reuse existing; QA P3/P4/P6 when applicable |
| CIA-70 | `entidades[].campos[]`, `reglas[]`, `flujos[].{pasos,alternos,criteriosAceptacion}`, `decisiones[]` | IA-P1/P3; QA P2/P10 as applicable |

The canonical schema has no AI-specific ID family and accepts HNN (not H-IA-NN) in `preguntasAbiertas[].hallazgo`; `decisiones[].origen` accepts HNN or PNN. The judge must map specialist IDs to consolidated IDs; mapping procedure remains to be agreed. Schema validation does not establish cross-ID integrity or semantic completeness.
