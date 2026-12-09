# ACMP schema-foundation reconciliation and new-chat handoff

## Document control

- Project: AI Chat Migration Protocol (ACMP)
- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Date: 2026-08-10
- Status: Governed continuation checkpoint; non-normative working decisions
- Purpose: Preserve the completed ChatGPT decision work, correct its numbering against the authoritative readiness register, and provide a Git-first continuation point for a fresh chat
- GACP repository: `blainesmith33/governed_artifact_continuity_protocol`
- GACP base/result commit: `b877af00bb0e4a30aa6875b87d1bcc51ee77f61a`
- Source readiness branch: `gacp/acmp-schema-readiness-assessment-20260807`
- Subject repository: `blainesmith33/ai_chat_migration_protocol`
- Authoritative ACMP commit assessed: `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`

## 1. Authority and limits

This handoff is the durable continuation record for the next ChatGPT session. It does not approve architecture, schema fields, machine schemas, implementation, or a merge. It records working decisions and the required reconciliation process.

The authority order for continuation is:

1. The ACMP authoritative conceptual baseline at commit `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`.
2. The readiness assessment and PASS receipt at GACP result commit `b877af00bb0e4a30aa6875b87d1bcc51ee77f61a`.
3. This handoff's recoverable working-decision summary.
4. Chat memory only as non-authoritative convenience.

The preceding chat completed 57 individual design questions, but the question labels drifted from the readiness assessment's D01-D18 register. The choices remain useful design evidence; their original labels are not authoritative decision IDs. The full verbatim question-and-answer transcript is not represented here and must not be claimed as a complete durable ledger. Where this handoff summarizes a choice, the next chat must map it to the correct readiness decision and identify any remaining ambiguity before publication as a decision proposal.

## 2. Verified GitHub issue resolution

The earlier GitHub read failures were not authorization failures. They resulted from looking for the assessment in the ACMP repository on `main`.

The verified location is:

- Repository: `blainesmith33/governed_artifact_continuity_protocol`
- Branch: `gacp/acmp-schema-readiness-assessment-20260807`
- Result commit: `b877af00bb0e4a30aa6875b87d1bcc51ee77f61a`
- Assessment: `handoffs/codex/2026-08-07/ACMP_Knowledge_Model_Data_Schema_Readiness_Assessment_2026-08-07.md`
- Receipt: `handoffs/codex/2026-08-07/ACMP_Knowledge_Model_Data_Schema_Readiness_Result_2026-08-07.json`

Authenticated repository access was verified. Public/raw-page access is not required for continuation.

## 3. Recoverable working decisions from the 57-question sequence

These are proposed working choices, not approved normative ACMP requirements.

### 3.1 Source preservation, lineage, and integrity

- Retained source content remains immutable while retained.
- Corrections create linked versions rather than overwriting retained source content.
- Authorized policy deletion must leave only policy-permitted audit evidence and must not be represented as silent disappearance.
- Provenance and lineage limitations, gaps, uncertainty, and unavailable information remain visible; ACMP must not invent missing evidence.
- Extraction categories remain extensible. Noise may be excluded from derived outputs but is not deleted from the preserved source merely because it is excluded.
- Citations to retained ACMP records bind to cryptographic integrity evidence, including the hash and algorithm needed to verify the exact cited version.
- External evidence preserves available integrity evidence and discloses later-verification limits.
- When legally and technically permitted, ACMP attempts to preserve cited external evidence as a Source Artifact. Pointer-only external citations remain allowed with explicit limitations.

These choices overlap the accepted source-preservation baseline and readiness decisions D04, D07-D09, and D17. They are not the readiness register's D01 or D02.

### 3.2 Identity — readiness D03

- Durable ACMP identity is independent of storage paths and URLs.
- External identifiers are retained as mappings, not substituted for ACMP identity.
- A stable logical-record ID and an immutable exact-version ID are distinct.
- UUIDv7 was selected as the working identifier form.
- IDs may be minted in a decentralized manner, with the issuer recorded.
- IDs are never reused.
- Identity collisions are quarantined and resolved through an auditable process rather than silently overwritten.

This substantially addresses D03, subject to reconciliation with D01-D02 and exact namespace, issuer, and uniqueness rules.

### 3.3 Citations and resolution — readiness D04

- Citations use a standard machine-readable structure and may carry an optional human-readable note.
- Internal citations identify the stable ACMP record ID and exact version ID.
- Storage paths and URLs are optional resolver hints, never citation identity.
- A stale resolver hint may be replaced or supplemented to locate the same exact version; resolution never redirects the citation to a newer version.
- Citations use precise source locations/selectors when available.
- Unresolved citations are preserved with structured resolution outcomes and disclosed limitations.
- Exact retained versions are integrity-bound.

This substantially addresses D04, but the source-region selector vocabulary and complete resolver outcome model still require reconciliation.

### 3.4 Time, actor, authorization, and human decisions — readiness D05

- Exact event time is recorded as a UTC instant, with the original timezone or offset retained when known.
- Inexact time preserves the known value and explicitly records precision or uncertainty; ACMP does not invent an exact time.
- Actors use a stable actor ID, actor type, and optional display information.
- Unknown actors do not cause evidence loss: preserve the action and mark the actor unknown or unresolved.
- Actor attribution status and supporting evidence distinguish claimed, inferred, verified, disputed, and unresolved identity.
- Original event time and ACMP capture/processing time are distinct.
- ACMP processing time is required; original event time is recorded when known or explicitly marked unavailable/unresolved.
- Authorized decisions record a structured authority basis with supporting evidence or references.
- Unverified or disputed authority is preserved, flagged, and subjected to governed review rather than treated as valid or discarded.
- Source acquisition records a structured authorization basis with supporting evidence; technical access alone does not prove authorization.
- A human decision has explicit structured scope: subject, permitted action, affected records or operation, limits, effective time, and applicable expiration or revocation.
- An amendment, expiration, or revocation does not alter the original decision; it creates a linked lifecycle event or successor decision.

This substantially addresses D05. The later Verification decision must still determine whether a human decision is nested, independently identified, or both.

### 3.5 Lifecycle — readiness D06

- ACMP defines shared lifecycle events and rules; each subsystem owns its detailed states and allowed transitions.
- Each lifecycle change preserves an immutable, timestamped event containing previous state, new state, responsible actor, authority, and reason.
- An erroneous lifecycle event remains immutable and receives a linked correction.
- Immutable lifecycle history is authoritative; a validated current-state projection may be stored for efficient retrieval.
- If the projection conflicts with event history, ACMP invalidates and rebuilds the projection from the authoritative events.

This substantially addresses D06, subject to D01-D03 dependencies and later subsystem state-machine decisions.

### 3.6 Record history and versioning — readiness D07

- Correction preserves the original immutable version and creates a linked corrected version.
- A new version identifies its immediate predecessor and classifies the relationship, such as correction, update, or supersession.
- Legitimate concurrent successor versions are both preserved and require governed reconciliation.
- Reconciliation creates a new version linked to all reconciled branches while preserving those branches unchanged.
- A reconciled version becomes authoritative only after governed approval.
- A denied reconciliation candidate and the denial decision are preserved; the candidate remains non-authoritative.
- Current authoritative version is derived from approved lifecycle and version relationships and may have a validated projection. Timestamp recency alone does not create authority.

This substantially addresses correction/version/reconciliation portions of D07. Rejection, exclusion, reprocessing, deletion, full edge directionality, and effective/current semantics still require explicit reconciliation with D08-D09 and D17.

### 3.7 Schema identification, evolution, migration, and validation — readiness D13-D15

- Schema version and record content/version history are separate.
- Every encoded record identifies the exact schema and schema version used.
- A published schema version is immutable; corrections require a new schema version.
- Every new schema version has a structured compatibility declaration relative to prior versions.
- An unknown or unsupported schema version is preserved and quarantined without reinterpretation.
- Schema migration preserves the original encoded record and creates a traceable transformed representation with complete migration provenance.
- A transformed representation must pass target-schema validation and preservation checks for required information and relationships before acceptance.
- A failed transformation is preserved as a quarantined, non-authoritative migration attempt with its validation results.

These choices primarily address D14 and parts of D13 and D15. They do not select a serialization format or dialect, media type, schema resolution mechanism, extension/unknown-field rules, error codes/paths, warning semantics, validation profiles, or the complete structural/semantic/referential validation model.

## 4. Correct readiness-register status

| Readiness decision | Status after this chat | Required continuation |
| --- | --- | --- |
| D01 serialized object registry | Unanswered | Begin here. Decide canonical serialized kinds, conditional concepts, profiles/subtypes, and whether supporting structures are standalone. Do not create persistent Verified Knowledge. |
| D02 common envelope/payload boundary | Unanswered | Decide shared envelope ownership and explicit required/conditional/unavailable/inapplicable/redacted/prohibited semantics. |
| D03 identity | Substantially answered as working choices | Reconcile exact namespace, issuer, and uniqueness details after D01-D02. |
| D04 citations/references | Substantially answered as working choices | Complete selector and resolver outcome semantics. |
| D05 time/actor/authority | Substantially answered as working choices | Reconcile human-decision representation with D10. |
| D06 lifecycle/events | Substantially answered as working choices | Confirm shared minimum after D01-D03. |
| D07 historical relationships | Partially answered | Complete the edge taxonomy and semantics after D08. |
| D08 provenance/transformation events | Unanswered as the authoritative D08 | Define operation identity/version, inputs/outputs, ordering, granularity, partial results, and explicit unknowns. |
| D09 lineage/reference edge registry | Unanswered | Define direction, cardinality, edge provenance, and unavailable/deleted target behavior. |
| D10-D12 subsystem semantics | Deferred | Address Verification, limitation/conflict, and Knowledge Object semantics after the shared foundation. |
| D13 serialization/schema identifiers | Partially answered | Choose format/dialect, media types, canonical schema IDs, resolution, and representation integrity. |
| D14 evolution/compatibility | Partially to substantially answered | Complete protocol/profile/classification versions, negotiation, deprecation, extensions, and unknown-field behavior. |
| D15 validation/errors | Partially answered | Define validation levels, error codes/paths, warnings, profiles, and conformance evidence. |
| D16-D18 Packaging, retention, Automation | Deferred | Keep these separately reviewable and dependency ordered. |

## 5. Required next-chat workflow

The next chat must use Git as the substantive source and should not ask the owner to paste this handoff or reconstruct the prior chat.

1. Read GACP `AGENTS.md` completely.
2. Verify this handoff branch and containing commit.
3. Read this handoff completely.
4. Read the readiness assessment and PASS receipt at result commit `b877af00bb0e4a30aa6875b87d1bcc51ee77f61a`.
5. Treat the working decisions above as proposed inputs, not approved normative requirements.
6. Continue one owner decision at a time, beginning with the true D01 serialized-object-registry question.
7. After D01-D02, reconcile D03-D07 rather than repeating already answered choices unless a real dependency conflict is found.
8. Complete D08-D09 and unfinished D13-D15 foundation choices.
9. Produce one non-normative reconciled foundation decision proposal in Git.
10. Give the owner one concise, informed approval gate for that proposal. Record each decision independently within the proposal so one disputed choice does not silently approve the rest.
11. Only after owner approval, draft the prose shared Data Schema Specification.

## 6. Owner workflow preferences and stop conditions

- Substantive handoffs, prompts, findings, and results move through Git; the owner is not used as an artifact courier.
- Continue one question at a time during owner decision work.
- Minimize owner approvals to genuine governed gates; routine bounded work should not create dozens of repetitive approvals.
- Do not merge, modify ACMP, populate `docs/schemas/`, create machine schemas, implement runtime behavior, or declare the 57 choices authoritative from this handoff.
- Stop for a material repository mismatch, missing required evidence, scope expansion, publication/sensitivity concern, validation failure, or genuine owner decision.
- Do not reopen the completed ACMP/KGI responsibility-boundary decision unless new contradictory evidence appears.

## 7. Immediate continuation question

The first substantive question in the new chat must address readiness D01: which concepts are serialized top-level object kinds, which are nested/supporting structures, and what profile/subtype mechanism is permitted, while preserving the accepted seven runtime concepts and prohibiting a persistent Verified Knowledge object.

