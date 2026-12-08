# DCA-170 / DCA-175 — Coordination record

2026-12-07 · Summary of messages provided by Rolando; not an independently retrieved chat export.

- Jannette ratified the shared specialist allocation accepted by Lucio; email/WhatsApp literal text remains FE/BE discussion. QA cites IA/BE dependencies; no duplicate findings. `ref` accepted as optional longitudinal ID, not a deduplication key.
- Common trial: INV-030, Mover candidato de etapa. Jannette announced freezing the prototype and reconstructing the module in Markdown (DCA-172). Neither actual frozen artifact nor its canonical ID mapping has been supplied here.
- Trial-specific routing: FE owns existing H-FE-03 (return to a previous stage) and H-FE-04 (roles discrepancy); Back cites both. C-BE-01 from IA refers to H-FE-04. Preserve general BE/QA ownership for server permissions/transitions without creating a second finding in this trial. Undo is not automatically equivalent to returning a stage.
- Lucio and Rolando agreed on one P10 structure: `ia[].evaluacion{rubrica, umbral, corridas, casosDorados[]}`. QA owns evaluation; AI owns behavior. The latest QA document uses camelCase. This is a shared proposal, not part of schema 1.1 or an approved 1.2.
- Latest QA removed P1/P5/P11, narrowed P3/P4/P9 to deadlines/data effects/language, retained P2/P6/P7/P8/P10. Do not renumber them. Full judge envelope, architectural profiles and integrated trial still pending.

## Received source fingerprints

- `schemas/spec.schema.json` (canonical 1.1): `1fb248e5a2704081f4331901d6e0be67b8fc27067e76d58b5ae06cca515137d7`.
- `guidelines/lineamientos-qa.md` (QA updated draft, 7 Dec): `ded51f2b589b875b3dec88103765a32813dbb70c7ac611cbfa8d75a96babdc71`.

Original files copied byte-for-byte. Coordination ratification does not approve every guideline, schema extension, candidate finding or architecture.
