# ACMP schema-foundation reconciled decision proposal

## Document control

- Project: AI Chat Migration Protocol (ACMP)
- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Date: 2026-08-10
- Status: Proposed; pending one owner approval gate; non-normative until approved
- Proposal scope: Readiness decisions D01-D18
- GACP repository: `blainesmith33/governed_artifact_continuity_protocol`
- Proposal branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- Proposal parent commit: `cac92c4fdaedc63f88dbc7f28eac4e55289ff8be`
- Readiness result commit: `b877af00bb0e4a30aa6875b87d1bcc51ee77f61a`
- Authoritative ACMP commit assessed: `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`
- Subject repository: `blainesmith33/ai_chat_migration_protocol`

## 1. Purpose and authority boundary

This artifact reconciles the recoverable 57-question working-decision summary with the readiness assessment's authoritative D01-D18 register. It records the owner's subsequent D01-D18 selections as one independently reviewable proposal.

This proposal is not an ACMP specification, schema, implementation, merge, or approval record. Until the owner approves it, every D01-D18 entry remains a non-normative working decision. Approval of this proposal will authorize drafting the prose shared Data Schema Specification under a later governed handoff; it will not by itself authorize machine schemas, runtime implementation, a named adapter, a RAG package profile, ACMP repository changes, or a merge.

The authority order used was:

1. The ACMP conceptual baseline at commit `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`.
2. The readiness assessment and PASS receipt at GACP result commit `b877af00bb0e4a30aa6875b87d1bcc51ee77f61a`.
3. The recoverable working-decision summary in the GACP handoff at commit `cac92c4fdaedc63f88dbc7f28eac4e55289ff8be`.
4. The owner's one-at-a-time D01-D18 selections in the continuation session.

## 2. Reconciliation result

- All 18 readiness decisions have a proposed resolution.
- The owner selected option A for every explicitly presented D01-D18 choice.
- D05-D07 were resolved by preserved earlier choices and their reconciled dependencies rather than being replayed as redundant questions.
- No contradiction was found between D01-D18 and the recoverable earlier choices.
- No decision creates persistent “Verified Knowledge,” turns eligibility into truth, transfers subsystem meaning to Automation or Reference, transfers ACMP authority to KGI, or gives ACMP external retention authority.
- The proposal supports eventual RAG-ready output by preserving portable identity, exact citations, provenance, verification scope, conflicts, limitations, immutable knowledge versions, and reproducible Consumer Package manifests.

### Evidence limitation

The handoff states that 57 design questions were completed, but Git does not contain a verbatim 57-entry question-and-answer ledger. It contains the complete recoverable working-decision summary. This audit therefore verifies all 18 reconciled decisions against every choice recoverable from the governed handoff; it does not claim a literal 57-row transcript comparison. No missing verbatim item is silently reconstructed or treated as authority.

## 3. Reconciled D01-D18 proposal

### D01 — Serialized object registry

ACMP has seven canonical top-level serialized object kinds:

1. Source Artifact
2. Knowledge Candidate
3. Verification Record
4. Knowledge Object
5. Reference Record
6. Workflow Execution Record
7. Consumer Package

Human decisions and provenance events remain supporting structures within their owning canonical records but may receive stable identifiers for citation and lifecycle tracking. A package manifest belongs to its Consumer Package. Profiles and subtypes may refine one of the seven kinds but cannot create a hidden eighth kind or weaken base rules. Persistent “Verified Knowledge” is prohibited.

### D02 — Common envelope and payload boundary

Every serialized object uses a minimal Protocol-owned envelope containing only shared contract information, including object kind, identity and version references, shared lifecycle and history references, traceability references, and applicable authority or limitation context. Each subsystem owns its domain content, detailed states, transitions, validation, and processing inside its payload.

Presence semantics are explicit:

- `required`: a value is present unless the field contract expressly permits an absence state;
- `conditional`: required when its declared condition applies;
- `unavailable`: relevant information cannot be supplied and the structured reason is recorded;
- `inapplicable`: the concept does not apply and is identified where silence would be ambiguous;
- `redacted`: information was withheld or removed under authority, retaining only permitted reason and policy evidence;
- `prohibited`: the field must not appear and causes validation failure if present.

Plain `null` or silent omission cannot disguise unknown, unavailable, or redacted information.

### D03 — ID namespace and uniqueness

Logical-record IDs and exact-version IDs occupy one ACMP-wide uniqueness namespace across all object kinds and issuers. Kind and issuer are metadata, not components required to establish uniqueness.

Durable identity is independent of paths and URLs. ACMP uses UUIDv7 as the working ID form, distinguishes stable logical IDs from immutable exact-version IDs, records decentralized issuers, preserves external identifiers as mappings, never reuses IDs, and quarantines collisions for auditable resolution. Final textual field encoding belongs in the prose Data Schema Specification.

### D04 — Citation selectors and resolution outcomes

ACMP citations bind to stable ACMP logical IDs, exact version IDs, and applicable integrity evidence. Storage locations and URLs are optional resolver hints, never citation identity. A hint may change only to locate the same exact version.

The shared selector model is typed and extensible, covering text spans, document pages or regions, media time ranges, structured-data paths, and binary byte ranges. Applicable selectors may be combined and profiles may add identified selector types without changing citation identity.

Resolution returns structured outcomes including exact resolution, unavailable or inaccessible target, authorized deletion, redaction, unsupported or invalid selector, selected region missing, ambiguity, integrity mismatch, and resolver failure. An unsuccessful resolution never silently redirects to another version or location.

### D05 — Time, actor, authority, and human decisions

Exact event time uses a UTC instant and preserves the original timezone or offset when known. Inexact time preserves the known value plus explicit precision or uncertainty. Original event time and ACMP capture or processing time remain distinct; processing time is required, while unavailable original time is represented explicitly.

Actors use stable IDs, actor types, and optional display information. Unknown actors do not cause evidence loss. Attribution status and evidence distinguish claimed, inferred, verified, disputed, and unresolved identity.

Authority is structured and evidence-linked. Technical access does not prove source authorization. A human decision records its subject, permitted action, affected records or operation, limits, authority basis, evidence, effective time, and expiration or revocation where applicable. Human decisions are supporting structures within their owning canonical records and may have stable IDs. Amendment, expiration, or revocation creates a linked successor or lifecycle event and never rewrites the original decision.

### D06 — Lifecycle and event semantics

Protocol defines shared immutable lifecycle events and rules; each subsystem owns its detailed state machine and allowed transitions. Each event records previous state, new state, time, actor, authority, and reason. Erroneous events receive linked corrections rather than mutation.

The immutable event history is authoritative. A validated current-state projection may be stored for efficient access, but it is rebuildable and must be invalidated and rebuilt if it conflicts with event history.

### D07 — Historical relationships and current authority

Correction, replacement, versioning, supersession, rejection, exclusion, reprocessing, reconciliation, and authorized deletion remain distinct typed relationships. New exact versions preserve their immediate predecessors and relationship meaning. Concurrent successors are preserved; reconciliation creates a new version linked to every reconciled branch without altering them.

Denied candidates and decisions remain in history and non-authoritative. Current-authoritative status is derived from approved lifecycle and relationship evidence, never timestamp recency alone. Relationship direction, cardinality, provenance, and unavailable-target behavior follow D09; deletion evidence is bounded by D17.

### D08 — Provenance and transformation events

Each semantically meaningful operation records an independently referenceable supporting event within its originating canonical record. The event includes stable event and operation-instance IDs, originating subsystem, operation type and version, exact input and output version references, ordering and correlation or parent references, original and processing times, applicable parameters or configuration versions, outcome status, and explicit missing evidence or limitations.

Compound operations use linked parent and child events. Outcomes distinguish complete, partial, failed, and unknown. The originating subsystem remains authoritative for its provenance. Reference may index or normalize it only with traceable normalization provenance and may never silently replace or strengthen the original meaning.

### D09 — Lineage and reference edge registry

Reference owns a shared, typed, extensible registry of directed relationship types. Each type defines meaning, direction, permitted source and target kinds, logical-record versus exact-version binding, cardinality, cycle rules, applicable inverse, and required provenance linking the edge to its D08 origin.

The core registry includes citation, derivation, correction, replacement, supersession, reconciliation, rejection, exclusion, reprocessing, verification, selection, and package inclusion. Identified profiles may add namespaced types without redefining core meanings.

When a target is unavailable, inaccessible, redacted, or policy-deleted, the permitted edge and target identity remain only to the extent D17 allows, with structured resolution status. ACMP does not redirect the edge, invent replacement evidence, or retain prohibited information.

### D10 — Verification Record scope and eligibility

Each Verification Record represents one append-only verification case and binds to one or more exact Knowledge Candidate versions evaluated together under the same declared scope. It preserves each evaluation activity, method and version, evaluator, evidence, time, limitations, and a separate outcome for every candidate.

Conflicts, uncertainty, incomplete evidence, and dissent remain visible. Human decisions are stably identifiable supporting structures with explicit authority and scope. Eligibility is an outcome for a specified ACMP action, such as creating or updating a Knowledge Object; it is not truth, general approval, organizational authority, or downstream acceptance. Automated evaluation may inform eligibility but cannot impersonate an authorized human decision. Reevaluation, amendment, or supersession creates linked history rather than overwriting the original case.

### D11 — Uncertainty, conflict, and limitation disclosures

ACMP defines a shared, extensible disclosure structure for uncertainty, conflicting claims or evaluations, omitted or unavailable information, deliberate derived-output exclusion, access restrictions, redaction, evidence and provenance gaps, and other known limitations.

Each disclosure identifies type, scope, affected records or fields, origin, evidence or rationale, applicable time, and resolution status. Free text may add context but cannot replace structured meaning. Subsystems may extend the structure without weakening it.

Summaries, Knowledge Objects, and Consumer Package projections retain applicable unresolved disclosures and links to full records, identify transformations or aggregation, preserve material conflict, and never convert absence into certainty. Confidence, completeness, eligibility, schema validity, and package validation do not imply truth or approval. Exclusion, rejection, deletion, redaction, and unavailability remain distinct.

### D12 — Knowledge Object identity and update semantics

Each Knowledge Object represents one coherent declared knowledge unit and uses immutable, evidence-linked exact versions. Multiple exact candidate versions may contribute when they share that scope and every contribution remains separately traceable.

Creation or update requires a D10 eligibility outcome specifically authorizing that action. Every contributing candidate, Verification Record, human decision, disclosure, and source lineage remains linked. An update retains the logical ID only when the same governed knowledge unit continues. Material changes of subject, scope, or meaning create a new logical ID with an explicit derivation, replacement, or supersession relationship.

Corrections, concurrent successors, reconciliation, and current-authoritative status follow D06-D09. Unresolved conflicts and limitations remain visible. No in-place overwrite or persistent “Verified Knowledge” object is permitted.

### D13 — Serialization, schema identity, and representation integrity

The required ACMP interchange baseline is UTF-8 JSON governed by JSON Schema Draft 2020-12. Implementations may use any internal storage technology.

Each encoded record identifies its ACMP media type, immutable canonical schema ID and exact version, applicable object kind and profile IDs, digest algorithm, and hash of the exact encoded representation. Schema IDs are stable absolute URIs independent of storage location. A trusted catalog maps IDs and versions to integrity-verified schema content; network retrieval may assist but is neither required nor automatically trusted.

Reformatting, transcoding, or migration that changes bytes creates a separately integrity-bound representation with provenance and cannot silently replace the preserved original. Future formats may be added through D14 profiles without weakening the JSON baseline or changing object meaning.

### D14 — Version evolution, compatibility, and extensions

Protocol, schema, classification-registry, and profile versions remain distinct and are identified exactly where applicable. Published schemas are immutable. Compatibility is explicitly declared and is never inferred solely from version numbers or structural validity.

Producers and consumers declare supported versions and profiles. Profiles identify their base schema, may add constraints, and cannot weaken or redefine core semantics. Extensions use owner-controlled namespaces and immutable versioned definitions. Unknown fields and extensions are preserved without reinterpretation when possible. Unsupported required extensions produce an explicit unsupported-profile outcome.

Breaking semantic changes require a new contract or profile version plus migration rules. Compatible additions still require a published compatibility declaration. Deprecation does not invalidate existing records or silently relabel classifications. Round-tripping must preserve unknown content. Unsupported versions are quarantined without reinterpretation; migrations preserve originals and create traceable transformed representations.

### D15 — Validation, errors, and conformance evidence

Validation reports these layers separately:

1. representation and integrity;
2. structural schema;
3. declared profile and extension;
4. object-specific semantic rules;
5. referential and lineage integrity;
6. applicable subsystem constraints.

Each result is `passed`, `failed`, `indeterminate`, `unsupported`, or `not evaluated`. Diagnostics contain a stable code, severity, layer, exact instance path, governing schema or rule, affected object and version, and explanation. Warnings cannot satisfy failed requirements or conceal missing validation.

Conformance evidence identifies validator and ruleset versions, schema and profile identities, input digest, validation time, layers performed, and complete results. Partial validation identifies what was not evaluated. Structural success does not imply semantic validity, truth, eligibility, human approval, downstream acceptance, or overall ACMP conformance. Failed migrations remain quarantined, non-authoritative attempts with their results.

### D16 — Consumer Package manifest and reference behavior

The manifest is part of its immutable Consumer Package and remains Packaging-owned. It identifies the exact package type, profile and versions, intended consumer, selection scope, exact selected object and version IDs, integrity and schema evidence, inclusion and exclusion context, transformations, lineage, disclosures, reproducibility limits, and whether each item is embedded, ACMP-referenced, or represented by a permitted external pointer.

Package profiles govern materialization modes. References always bind to exact versions. Embedded transformations retain original links and their own integrity evidence. Unresolved or inaccessible references are permitted only when the profile allows them and the limitation is explicit.

Package validation does not imply truth, approval, consumer compatibility, successful import, or downstream acceptance. Acknowledgment, rejection, partial import, or failure is linked append-only handoff evidence and never mutates the original package.

### D17 — Retention-policy references and deletion evidence

Retention and deletion authority remain external. ACMP never defines retention periods, decides deletion eligibility, or grants deletion authority. When authorized deletion or redaction occurs, ACMP records only evidence permitted by the controlling policy.

Where allowed, an event identifies the exact external policy or authority reference, authorized actor or process, affected logical records, versions or regions, requested and effective times, action type, scope, outcome, known limitations, and permitted residual-evidence categories.

Tombstones, edges, selectors, hashes, identifiers, reasons, and policy details survive only when permitted. References never redirect to substitute content. When allowed they return explicit deleted, redacted, or unavailable outcomes. If policy prohibits the target identifier or details, the record retains only the least informative compliant marker, or nothing when no residual evidence is authorized, and discloses the resulting lineage limitation where permitted.

### D18 — Workflow execution, gates, retries, and idempotency

Each Workflow Execution Record represents one declared invocation. It records the exact workflow definition and version, initiator, scope, inputs, authority context, linked subsystem operations and D08 events, append-only execution events, identified attempts, gate requirements and results, failures, partial outcomes, retries, resumptions, compensating operations, and a rebuildable D06 current-state projection.

A human-authorization gate is satisfied only by an applicable, unexpired D05/D10 human decision whose scope expressly permits the action. Automation cannot infer, broaden, or manufacture approval.

Every retry creates a linked attempt. Idempotency keys are scoped to workflow definition, operation, exact inputs, and relevant authority. Changed input or authority creates a new scope. ACMP does not promise exactly-once execution; duplicates, indeterminate outcomes, and partial completion remain visible. Compensation is a new operation, never fictional erasure. Automation coordinates subsystem work but does not own subsystem meaning, Verification eligibility, Package selection, human decisions, or downstream acceptance.

## 4. Audit against recoverable earlier choices

| ID | Recovered evidence reconciled | Audit result | RAG consequence |
| --- | --- | --- | --- |
| D01 | Seven accepted record concepts; no persistent Verified Knowledge; unresolved supporting structures | Compatible; D01 closes the standalone-versus-supporting ambiguity without adding a kind | RAG sources can use stable canonical record kinds without inventing a separate truth object |
| D02 | Missing information stays visible; values are not invented; Protocol/subsystem boundary | Compatible; adds explicit presence states and a minimal shared envelope | RAG projections can distinguish absent, redacted, unavailable, and inapplicable content |
| D03 | Path-independent IDs; external mappings; logical/version split; UUIDv7; decentralized issuers; no reuse; collision quarantine | Compatible; ACMP-wide uniqueness closes the remaining namespace question | RAG chunks and metadata can retain portable, backend-independent identity |
| D04 | Machine-readable exact-version citations; resolver hints only; precise selectors; integrity binding; unresolved outcomes | Compatible; typed selectors and complete outcomes close the remaining gaps | Retrieved material can point to exact evidence regions without version drift |
| D05 | UTC/original time; inexact-time disclosure; actor status; processing time; authorization evidence; scoped decisions; expiry/revocation | Compatible; D01/D10 clarify stable supporting-decision identity | RAG output can expose who decided what, under which authority and time scope |
| D06 | Shared immutable events; subsystem state machines; corrected events; rebuildable projections | Compatible; no universal subsystem-status enum introduced | Indexes may cache current state while durable history remains recoverable |
| D07 | Immutable correction; predecessor relationships; concurrent branches; reconciliation; approval-derived authority | Compatible; D09 and D17 complete direction, cardinality, and deletion seams | RAG indexing can select governed current versions without erasing earlier or competing knowledge |
| D08 | Provenance gaps remain visible; subsystem-originated provenance remains authoritative | Compatible; operation identity, ordering, granularity, and partial results are now explicit | RAG content can retain transformation lineage and avoid invented provenance |
| D09 | Reference owns links/history; corrections and exclusions preserve history; deleted targets remain policy-bounded | Compatible; typed registry preserves originating provenance | RAG packages can traverse citations, derivations, and selections consistently |
| D10 | Human decisions require scope and authority; automated activity cannot be approval | Compatible; eligibility is action-scoped and append-only | RAG inclusion can be governed without labeling content universally true |
| D11 | Uncertainty, gaps, exclusion, and limitations remain visible | Compatible; shared structured projection rules prevent loss | RAG answers and source packages can retain conflict and uncertainty metadata |
| D12 | Eligible candidates may create/update portable Knowledge Objects; history must remain | Compatible; immutable unit identity and update rules close the blocking ambiguity | Knowledge Objects become stable, traceable units suitable for later chunking and retrieval |
| D13 | Exact schema/version; immutable schemas; original representation preserved through migration | Compatible; JSON, JSON Schema 2020-12, media types, catalog resolution, and digest rules complete D13 | RAG ingestion receives a predictable interoperable representation with integrity evidence |
| D14 | Explicit compatibility; unsupported versions quarantined; traceable migrations | Compatible; layered version/profile and unknown-extension rules complete D14 | RAG consumers can declare supported profiles and reject unsafe interpretations |
| D15 | Target validation and preservation checks; failed migrations quarantined | Compatible; layered diagnostics and conformance evidence complete D15 | RAG pipelines can distinguish structural success from semantic and lineage conformance |
| D16 | Independent packages; exact selection, lineage, disclosures, handoff; no downstream acceptance | Compatible; immutable exact-version manifest closes embedding/reference behavior | A later RAG profile can reproducibly package selected governed objects and disclosures |
| D17 | Source immutability plus authorized policy deletion; only permitted audit evidence remains | Compatible; external-policy boundary and minimum residual evidence are explicit | RAG indexes can remove or mark content without fabricating replacement evidence or retaining prohibited data |
| D18 | Automation coordinates packaging and gates but owns neither meaning nor approval | Compatible; append-only attempts and scoped idempotency close workflow semantics | Automated RAG package builds can retry safely while preserving gates and failure evidence |

## 5. RAG-readiness interpretation

This proposal deliberately prepares ACMP records for eventual RAG use without making RAG the universal storage model.

Once the approved decisions are converted into prose contracts and later machine schemas, ACMP can produce:

- immutable Source Artifacts with exact regions and integrity evidence;
- extracted Knowledge Candidates tied to those regions;
- scoped Verification Records and human eligibility decisions;
- immutable, evidence-linked Knowledge Objects that preserve conflict and limitations;
- Reference edges that make provenance and version history traversable;
- Consumer Packages whose exact manifests can be specialized by a future RAG profile.

A future RAG package profile may define chunking, embeddings, retrieval metadata, consumer limits, and materialization rules. Those are not approved here. D16 supplies the generic package contract so RAG can be requested independently from migration or another package type; no Migration/RAG pairing is required.

## 6. Material consequences and risks

If approved:

- ACMP gains a coherent semantic foundation from preserved source through packaged output.
- JSON and JSON Schema Draft 2020-12 become the required interchange baseline, though internal storage remains implementation-neutral.
- Seven top-level kinds remain stable while supporting decisions, events, and manifests remain owned structures rather than type proliferation.
- Exact-version identity, provenance, uncertainty, and deletion limits must survive projections and packaging.
- Eligibility, schema validity, package generation, and completed automation remain explicitly weaker than truth, human approval, or downstream acceptance.

The main implementation risk is accidental loss of these distinctions when field names and schemas are drafted. That risk must be controlled through the prose specification, schema-module mapping, positive and negative fixtures, referential tests, history tests, human-authority tests, compatibility tests, and package-selection fixtures required by the readiness assessment.

## 7. Explicit exclusions

This proposal does not:

- modify ACMP or populate `docs/schemas/`;
- create or approve machine schemas, field names, enums, APIs, persistence, or runtime behavior;
- approve a RAG profile, embedding model, vector database, chunking strategy, provider adapter, or package format beyond the generic JSON interchange baseline;
- require Migration and RAG packages as a pair;
- define an external retention schedule or grant ACMP deletion authority;
- create an ACMP/KGI mapping or reopen ADR-0008;
- merge any branch or declare these decisions authoritative before owner approval.

## 8. Single owner approval gate

The owner may approve, amend, or reject each entry independently. A blanket approval applies to D01-D18 only as written in this exact artifact; it does not extend to the exclusions above.

Proposed approval statement:

> I approve D01-D18 in `ACMP_Schema_Foundation_Reconciled_Decision_Proposal_2026-08-10.md` as ACMP's schema-foundation decisions. This approval authorizes the next governed phase to draft the prose shared Data Schema Specification from these decisions. It does not authorize ACMP repository modification, machine-schema creation, runtime implementation, a RAG package profile, a merge, or any excluded action.

After approval, GACP must record the exact approved artifact identity and approval evidence before the prose specification phase begins. Any amended decision must be identified explicitly; unchanged decisions may be approved independently without being reopened.
