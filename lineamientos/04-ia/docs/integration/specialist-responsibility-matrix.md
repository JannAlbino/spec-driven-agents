# Specialist responsibility matrix

Version 1.3.1 · Coordination allocation ratified 7 Dec 2026; other design details and complete judge contract remain proposed. Source: Jannette/Lucio messages, updated QA guidelines and common template. Classification remains cross-functional.

| Concern | Primary finding owner | What other specialists cite | Status |
| --- | --- | --- | --- |
| Agent purpose, inputs/outputs, autonomy, forbidden decisions | AI | BE contracts; QA expected behavior; FE presentation | Agreed split |
| Agent tool selection, interpretation, unknown results and refusal | AI | BE enforcement; QA cases | Agreed split |
| Authorized operation, role/tenant matrix, API and effective enforcement | BE | AI behavior within permitted scope; FE/QA cite role conflicts; INV-030 H-FE-04 is existing FE finding | Agreed split |
| Agent confirmation behavior and trace requirements | AI | BE validity/persistence; FE visible confirmation; QA proof | Ratified split |
| Confirmation server enforcement, idempotency, persistence | BE | QA checks final data state; AI does not retry blindly | Ratified split: QA data state, FE visible confirmation, BE cites idempotency |
| Literal error message | FE | QA/BE/AI cite; AI owns semantic truth of result | Ratified 7 Dec |
| Entire special/alternate flow missing | QA | FE/BE/AI cite; AI owns distinct agent-specific behavior | Ratified 7 Dec |
| Data domain (type, required, ranges, empty) | QA | FE/BE cite; BE enforces | Ratified 7 Dec |
| Double submission/retry: final data state | QA | FE confirmation, BE idempotency, AI behavior | Ratified 7 Dec |
| Terminology and glossary | QA | FE formats dates, zone, currency; QA business deadlines with zone | Ratified 7 Dec |
| Accessibility | FE | QA cites; QA owns measurable latency, volume, language | Ratified 7 Dec |
| Notification event/channel | BE | FE text in app; QA verifies | Ratified 7 Dec |
| Email/WhatsApp literal text | TBD | Do not assume ownership; route to judge | Open |
| Forbidden state transitions | QA | BE response/enforcement; AI respects defined transition; INV-030 H-FE-03 is existing FE finding | Ratified 7 Dec |
| Evaluation rubric, threshold, trials, golden cases | QA | AI provides expected behavior, model/tool trace | Agreed split |
| Dependency register | QA | BE/AI-owned gaps cited to responsible area; QA owns register completeness | Ratified 7 Dec |
| AI-facing data, context, model restrictions | AI | Legal determines permitted processing; BE enforces; QA verifies | Boundary detail; not an independent approval |
| Privacy/legal decision itself | Legal or authorized owner via PO | AI/BE/QA cite effects; no specialist decides the law | Boundary detail; not an independent approval |
| Project characterization and classification | Cross-functional; DCA-175 supplies criteria | FE, BE, Data, DevOps, Security, Legal, QA, AI supply evidence; Architecture/authorized role approves | Approval authority pending |
| Deduplication and integrated verdict | Judge / coordination | All specialists supply evidence; one underlying issue | DCA-170 integration |

## Routing procedure

1. Identify the underlying decision/defect and exact source location. Distinguish a missing business rule from a missing enforcement or verification detail.
2. If owned by AI, issue one H-IA finding and associate the affected CIA checks in results. If another area owns it, emit a separate citation; do not count it as an AI finding. If ownership is unresolved, ask the judge to route it without inflating totals.
3. Distinct concerns may share evidence: e.g. role discrepancy belongs to BE; agent claiming success after a timeout belongs to AI. Do not merge different decisions just because they reference one story.
4. `ref` tracks a specialist's issue across reviews, never a deduplication key. The judge decides its deduplication method. Keep proposals and approvals explicit.

For the integrated trial, record ownership agreement version and adjudicate disputes with coordination. No automatic changes to peer guidelines.

## 1.3 adjudication

Classify once, independently: Product supplies requirements, FE/BE/Data/DevOps/QA/Security/Legal/AI supply evidence and Architecture/authorized owner approves. AI owns functional agency and restrictions, not server controls or QA metrics. A pending decision properly tracked is still unresolved; QA owns general tracking. When inherited rules already cover the behavior, do not emit a local finding. A product extension is a refinement, not another finding. Keep actual duplicate judgment with the judge; `ref` is not the deduplication key.

## Ratified trial routing

C-BE-01 refers to existing H-FE-04 (Front); Back remains server authorization owner and cites it for this trial. C-QA-02 refers to H-FE-03 only for returning a stage; undo semantics and data state are distinct. QA retains transition/test ownership generally. No extra finding for the same issue. Email/WhatsApp text remains open. P10 uses `ia[].evaluacion{rubrica, umbral, corridas, casosDorados[]}`; QA owns evaluation. See [coordination record](../../references/organizational/spec-reviewer/dca-170/coordination/coordination-2026-12-07.md).
