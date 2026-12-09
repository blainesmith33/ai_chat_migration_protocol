# ACMP Shared Data Schema Specification — governed draft

## Document control

- Project: AI Chat Migration Protocol (ACMP)
- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Date: 2026-08-10
- Status: Proposed prose specification; non-normative pending owner approval
- Scope: Shared serialized-data contract derived from approved decisions D01-D18
- Subject repository: `blainesmith33/ai_chat_migration_protocol`
- Authoritative ACMP baseline: `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`
- Governing proposal commit: `05f840b946c2eeac1c639974ab97227c043b60f1`
- Governing approval-record commit: `e8e6e7f481676cb1aa4d76536439173cb824203a`
- Proposed GACP branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- Proposed GACP path: `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Draft_2026-08-10.md`

## 1. Status and authority

This document converts the owner-approved D01-D18 schema-foundation decisions into a testable shared prose contract. It is a review artifact, not yet an authoritative ACMP specification.

Until separately approved and integrated into ACMP:

- the requirements in this document are proposed;
- the field names and tokens in this document are proposed canonical vocabulary;
- no JSON Schema, runtime behavior, persistence model, adapter, API, or implementation is authorized;
- no file in the ACMP repository is modified;
- no RAG-specific profile, chunking method, embedding model, vector database, or retrieval policy is approved;
- no receiving system, including KGI, is required to accept or interpret an ACMP record.

After owner approval, this document may become the semantic source for separately governed machine schemas and conformance fixtures. Machine schemas do not become normative merely because they are generated or committed.

## 2. Conformance language

The words **MUST**, **MUST NOT**, **REQUIRED**, **SHOULD**, **SHOULD NOT**, and **MAY** express proposed conformance requirements in this document.

A serialized record conforms only to the layers actually evaluated under section 19. Structural schema validity alone is not overall ACMP conformance and does not establish truth, completeness, eligibility, human approval, package fitness, successful import, or downstream acceptance.

## 3. Contract ownership

Protocol owns the shared rules in this document. Runtime subsystems retain ownership of their payload semantics, detailed states, transitions, validation, and processing.

| Contract area | Semantic owner | Shared-schema responsibility |
| --- | --- | --- |
| Envelope, object registry, shared presence rules | Protocol | Common invariants and dispatch |
| Source Artifact payload | Ingestion | Retained content, acquisition context, integrity activity, and source limitations |
| Knowledge Candidate payload | Extraction | Candidate content, classifications, source-region use, and extraction limitations |
| Verification Record payload | Verification | Evaluation cases, evidence, scoped outcomes, and human decisions |
| Knowledge Object payload | Knowledge | Governed knowledge-unit content and eligible create/update behavior |
| Reference Record payload and edge registry | Reference | Durable resolution, citations, cross-object lineage, and historical edges |
| Workflow Execution Record payload | Automation | Coordination attempts, gates, retries, failures, and compensation history |
| Consumer Package payload and manifest | Packaging | Selection, materialization, reproducibility, and handoff evidence |

Reference MAY index or normalize provenance emitted by another subsystem, but MUST preserve the originating record and MUST record normalization provenance. Automation MAY coordinate another subsystem but MUST NOT acquire that subsystem's semantic authority.

## 4. Interchange representation

### 4.1 Required baseline

The required ACMP interchange baseline is UTF-8 JSON governed by JSON Schema Draft 2020-12. The proposed common record media type is `application/vnd.acmp.record+json`; profile-specific media types require their own approved definitions.

Each record MUST be one JSON object. A conforming interchange representation MUST use UTF-8, MUST NOT contain a byte-order mark, and MUST be valid JSON. Implementations MAY use any internal storage technology.

JSON object member ordering and insignificant whitespace are not semantic. When exact bytes are preserved, integrity evidence binds those exact bytes as described in section 10.

### 4.2 Top-level form

Every canonical record MUST contain two required core semantic top-level members:

- `envelope`: Protocol-owned shared contract information;
- `payload`: the owning subsystem's domain content.

Profiles MAY permit additional top-level extension members only through the extension rules in section 17. An extension MUST NOT redefine `envelope`, `payload`, or any core semantic term.

The common envelope is intentionally minimal. Subsystem fields, detailed status values, transition rules, and processing controls MUST remain in `payload` or an identified profile.

## 5. Canonical object registry

ACMP defines exactly seven canonical top-level serialized object kinds.

| Human-readable kind | Proposed `object_kind` token | Payload owner |
| --- | --- | --- |
| Source Artifact | `source_artifact` | Ingestion |
| Knowledge Candidate | `knowledge_candidate` | Extraction |
| Verification Record | `verification_record` | Verification |
| Knowledge Object | `knowledge_object` | Knowledge |
| Reference Record | `reference_record` | Reference |
| Workflow Execution Record | `workflow_execution_record` | Automation |
| Consumer Package | `consumer_package` | Packaging |

The registry is closed for core kinds. A profile or subtype MAY refine one of these kinds but MUST NOT create a hidden eighth kind or weaken the base kind's rules.

Human decisions, lifecycle events, provenance events, attempts, disclosures, package manifests, validation reports, and handoff evidence are supporting structures owned by a canonical record. They MAY have stable IDs and MAY be referenced independently, but they are not additional top-level kinds.

ACMP MUST NOT create a persistent `verified_knowledge` kind. Verification eligibility is scoped evidence for a specific ACMP action; it is not a universal truth object.

## 6. Common envelope

### 6.1 Required members

Every `envelope` MUST contain:

- `object_kind`;
- `logical_id`;
- `version_id`;
- `issuer`;
- `contract`;
- `created`;
- `lifecycle`;
- `traceability`;
- `disclosures`;
- `profiles`;
- `extensions`.

`object_kind`, `logical_id`, and `version_id` are strings. `issuer`, `contract`, `created`, `lifecycle`, and `traceability` are objects. `disclosures` and `profiles` are arrays and MAY be empty. `extensions` is an object and MAY be empty. A required envelope member MUST NOT be replaced by plain `null`.

### 6.2 Envelope member meanings

| Member | Shared meaning |
| --- | --- |
| `object_kind` | One token from section 5 |
| `logical_id` | Stable identity of the governed logical record |
| `version_id` | Immutable identity of this exact semantic version |
| `issuer` | Actor or system context that minted the ACMP IDs |
| `contract` | Protocol, schema, media type, and compatibility identities |
| `created` | Required ACMP processing time and available original-time context |
| `lifecycle` | Immutable lifecycle-event references plus optional rebuildable projection |
| `traceability` | References to provenance events, citations, and historical or lineage edges |
| `disclosures` | Applicable shared uncertainty, conflict, omission, redaction, and limitation structures |
| `profiles` | Exact identified profiles applied to the record |
| `extensions` | Namespaced extension content governed by section 17 |

`traceability` MAY contain owned structures or exact references to supporting structures in the same or another record. It MUST NOT duplicate originating provenance in a way that silently changes meaning.

## 7. Presence and absence semantics

### 7.1 Contract declarations

Every field contract MUST classify the field as one of:

- `required`: a value MUST be present unless that contract expressly permits a structured absence state;
- `conditional`: a value MUST be present when the stated condition is true;
- `optional`: the value MAY be omitted because its presence carries no required semantic distinction;
- `prohibited`: the member MUST NOT appear and its presence is a validation failure.

Optionality MUST NOT be used to conceal unavailable, unknown, redacted, or inapplicable information when the distinction matters to interpretation.

### 7.2 Structured absence

When a field's concept is relevant but a normal value cannot be supplied, the field MUST contain an `absence` object if its contract permits absence. The object MUST contain `state` and MAY contain only policy-permitted supporting context.

Allowed `state` tokens are:

- `unavailable`: relevant information cannot be supplied;
- `unknown`: the information may exist but is not known from available evidence;
- `inapplicable`: the concept does not apply in this context;
- `redacted`: information was withheld or removed under authority.

An `absence` object SHOULD identify a stable reason code, origin, applicable authority or policy reference, effective time, affected scope, and disclosure reference when permitted and known. It MUST NOT expose information prohibited by policy.

Core ACMP contracts MUST NOT use plain JSON `null` as a semantic value. Silent omission MUST NOT substitute for structured absence when a field is required, conditional under a satisfied condition, or necessary to distinguish meanings.

Deletion, exclusion, rejection, redaction, unavailability, and inapplicability are distinct and MUST NOT share one catch-all token.

## 8. Identity and issuer contract

### 8.1 ACMP IDs

All newly minted ACMP IDs use UUIDv7. The proposed canonical JSON spelling is the lowercase, hyphenated 36-character UUID text form.

At minimum, every `logical_id` and `version_id` MUST be globally unique across all ACMP object kinds and issuers. An ID MUST NOT be reused, reassigned, or made meaningful by a filesystem path, URL, object kind, issuer, or repository location.

Supporting structures that receive ACMP IDs SHOULD use the same UUIDv7 textual form and MUST NOT reuse an existing ACMP ID. Their IDs do not make them top-level object kinds.

### 8.2 Logical and exact-version identity

`logical_id` identifies one governed logical record across its valid versions. `version_id` identifies one immutable exact semantic version.

Any semantic content change MUST create a new `version_id`. A changed subject, scope, or meaning that no longer represents the same governed unit MUST also create a new `logical_id` and a typed relationship to its predecessor where applicable.

Timestamps, paths, URLs, display names, and hashes MUST NOT substitute for ACMP IDs.

### 8.3 Issuer

`issuer` MUST identify:

- a stable issuer ID;
- issuer type;
- minting method or implementation identifier when known;
- applicable issuer or minting-rule version when known.

Issuers are decentralized. No central online allocator is required. A collision MUST quarantine the affected records and produce auditable diagnostics; an implementation MUST NOT silently remint, overwrite, or reinterpret a colliding ID.

### 8.4 External identifiers

External IDs MUST be represented as mappings, not ACMP identity. A mapping MUST identify the external namespace or system, external value, mapping scope, evidence, applicable time, and mapping status. An external-ID match MUST NOT imply ACMP/KGI identity equivalence or downstream acceptance.

## 9. Time, actor, authority, and human decisions

### 9.1 Time values

An exact time value MUST contain a UTC instant in RFC 3339 form using `Z`. When known, it SHOULD preserve the original timezone name or numeric offset separately.

An inexact time MUST preserve the known value and MUST declare its precision or uncertainty. It MUST NOT be silently coerced to a falsely exact instant.

Original event time and ACMP processing time are distinct. ACMP processing time is REQUIRED for every newly created record and supporting event. If original time is relevant but unavailable, structured absence is REQUIRED.

### 9.2 Actors and attribution

An actor reference MUST contain a stable actor ID and actor type. Display information is optional and non-identifying. Actor types MUST distinguish at least human, organization, service, automated agent, and unknown or unresolved actor.

Attribution MUST distinguish `claimed`, `inferred`, `verified`, `disputed`, and `unresolved`. Attribution evidence and method/version MUST be linked when available. An unknown actor MUST NOT cause the action or evidence to be discarded.

### 9.3 Authority

Authority is external evidence recorded by ACMP; ACMP does not create it. An authority structure MUST identify its basis, scope, subject, permitted action, evidence, effective time, and expiration or revocation when applicable and known.

Technical access, possession of data, automated confidence, schema validity, and workflow completion MUST NOT be treated as authorization.

### 9.4 Human decisions

A human decision is an owned supporting structure and MAY have a stable `decision_id`. It MUST contain:

- the human actor reference and attribution status;
- decision subject;
- permitted or denied action;
- affected records, versions, regions, or operation scope;
- authority basis and evidence;
- decision outcome;
- effective time;
- limitations;
- expiration and revocation context when applicable;
- links to amendments, successors, or superseding decisions.

Automated activity MAY inform or present a decision but MUST NOT be encoded as a human decision. Amendment, expiration, or revocation MUST create a linked event or successor and MUST NOT rewrite the original decision.

## 10. Representation integrity and schema identity

### 10.1 Contract identity

`contract` MUST identify:

- the ACMP media type;
- the immutable canonical schema ID as an absolute URI;
- the exact schema version;
- the Protocol version.

The envelope's `profiles` member MUST identify every applied profile ID, exact profile version, base schema, and whether the profile is required or optional. Applicable classification-registry identities and exact versions MUST be present in the owning payload or profile-defined location when used.

Schema IDs MUST be independent of storage location. A trusted catalog MUST map schema ID and exact version to integrity-verified schema content. Network retrieval MAY assist resolution but MUST NOT be required or automatically trusted.

### 10.2 Exact-byte integrity binding

An integrity binding MUST identify the digest algorithm, digest value, byte length, media type, and exact `version_id` of the encoded representation.

Because bytes cannot contain a non-circular digest of themselves, the digest of the exact encoded record MUST be carried in a detached integrity binding associated with those bytes, such as a package manifest entry, sidecar, content-addressed store record, or transport metadata. That detached binding is a supporting structure, not an eighth canonical object kind.

If an in-record integrity member is used, it MAY bind a defined component or a canonicalized projection, but it MUST NOT be labeled the digest of the exact full encoded record. Component and canonicalized-projection digests MUST declare their coverage and canonicalization method.

Reformatting, transcoding, reserialization, or migration that changes bytes creates a new integrity-bound representation and provenance. It MUST NOT silently replace the preserved representation. A byte-level representation change does not necessarily create a new semantic `version_id`; the representation binding MUST make that distinction explicit.

## 11. Citations, selectors, and resolution

### 11.1 Citation identity

A citation MUST bind to:

- target `logical_id`;
- exact target `version_id`;
- applicable selector or selectors;
- applicable exact-byte or component integrity evidence.

Paths and URLs are optional resolver hints. They MUST NOT be citation identity and MUST NOT cause drift to another version. A hint MAY change only to locate the same exact version.

### 11.2 Selector registry

Core selector types are:

| Selector type | Required semantic coordinates |
| --- | --- |
| `text_span` | declared text representation plus start and end offsets and offset unit |
| `document_region` | page identifier and optional geometric region with declared coordinate system |
| `media_time_range` | start and end time with declared time unit and track when applicable |
| `structured_data_path` | path language and exact path expression, with JSON Pointer required for JSON |
| `byte_range` | zero-based start offset and byte length in the identified byte representation |

End positions for spans and time ranges are exclusive unless an identified profile expressly declares another convention. Combined selectors MUST declare whether they are cumulative constraints, alternate locators, or distinct selected regions.

Profiles MAY add namespaced selector types without changing citation identity or redefining core selector meaning.

### 11.3 Resolution outcomes

Resolution MUST return one of these structured outcome categories:

- `resolved_exact`;
- `target_unavailable`;
- `target_inaccessible`;
- `target_deleted`;
- `target_redacted`;
- `selector_unsupported`;
- `selector_invalid`;
- `selected_region_missing`;
- `ambiguous`;
- `integrity_mismatch`;
- `resolver_failure`.

The result MUST identify the attempted citation, resolver and version, time, evidence, and applicable disclosures. An unsuccessful outcome MUST NOT silently resolve to another target, version, location, or region.

## 12. Lifecycle and historical relationships

### 12.1 Lifecycle events

Protocol defines a shared immutable lifecycle-event structure. Each event MUST identify:

- stable event ID;
- owning record and exact version;
- previous and resulting subsystem state when applicable;
- event type;
- original and processing time;
- actor and authority context;
- reason and evidence;
- originating subsystem;
- correction or predecessor links when applicable.

Subsystems define their state vocabularies and allowed transitions. ACMP MUST NOT impose a universal subsystem-status enum.

Lifecycle event history is authoritative. A stored current-state projection MAY be used for efficient access but MUST be reproducible from validated events and MUST be invalidated when inconsistent with them. An erroneous event receives a linked correction; it is not mutated or erased.

### 12.2 Shared edge registry

Every lineage or history edge MUST identify its stable edge ID, type, source, target, direction, logical-versus-exact binding, origin provenance, applicable time, and current resolution status.

Core relationship meanings are:

| Edge type | Direction | Shared meaning |
| --- | --- | --- |
| `cites` | citing record to exact target version or region | Uses the target as identified evidence or context |
| `derived_from` | output version to exact input version | Output was produced using the identified input |
| `corrects` | corrected version to erroneous version | Preserves a correction without rewriting history |
| `replaces` | replacement record/version to replaced record/version | Replacement is intended for the declared scope |
| `supersedes` | successor to superseded predecessor | Successor has approved precedence in the declared scope |
| `reconciles` | reconciled version to each input branch version | New version reconciles multiple preserved successors |
| `rejects` | decision-owning record to evaluated candidate/version | Candidate was rejected for the recorded scope |
| `excludes` | selecting or deriving record to excluded version/region | Material was deliberately omitted from a derived output |
| `reprocesses` | new output or execution to prior input/output/execution | Material was processed again under identified context |
| `verifies` | Verification Record to exact candidate version | Candidate was evaluated in the verification case |
| `selects` | Consumer Package to exact selected object version | Object was selected for the package scope |
| `includes` | Consumer Package to exact embedded or referenced item | Item is represented in the package manifest |

Reference owns the registry and MUST define permitted source and target kinds, cardinality, cycle rules, and inverses in the later Reference-specific contract. Until that contract is approved, this table defines shared meanings but does not authorize implementations to invent permissive cardinalities.

Correction, replacement, supersession, rejection, exclusion, reprocessing, deletion, and redaction MUST remain distinct. Current-authoritative status MUST derive from approved lifecycle and relationship evidence, not timestamp recency alone.

Concurrent successors MUST remain visible. Reconciliation creates a new version linked to every reconciled branch without modifying those branches.

## 13. Provenance and operation events

Each semantically meaningful operation MUST record an independently referenceable provenance event owned by the canonical record produced or principally affected by the originating subsystem.

An event MUST identify:

- `event_id` and `operation_instance_id`;
- originating subsystem;
- operation type and exact version;
- exact input and output version references;
- sequence, parent, and correlation context when applicable;
- original and processing times;
- actor, automated agent, and authority context as applicable;
- parameters or exact configuration-version references when relevant;
- outcome: `complete`, `partial`, `failed`, or `unknown`;
- errors, omissions, unresolved evidence, and limitations;
- supporting integrity and validation evidence.

Compound operations use parent and child events. Ordering MUST be explicit where sequence matters and MUST NOT be inferred only from timestamps.

The originating subsystem is authoritative for the event meaning. Reference normalization MUST link both the source event and the normalization event and MUST NOT strengthen uncertain or incomplete provenance.

## 14. Shared disclosures

The shared disclosure registry includes:

- `uncertainty`;
- `conflict`;
- `omission`;
- `unavailable_information`;
- `derived_output_exclusion`;
- `access_restriction`;
- `redaction`;
- `evidence_gap`;
- `provenance_gap`;
- `compatibility_limitation`;
- `reproducibility_limitation`;
- `other_known_limitation`.

Each disclosure MUST identify:

- stable disclosure ID when independently referenced;
- disclosure type;
- scope and affected records, fields, versions, or regions;
- origin and applicable actor or subsystem;
- evidence or rationale;
- applicable time;
- resolution status;
- links to related or superseding disclosures;
- policy-minimized detail when access, redaction, or deletion rules apply.

Free text MAY supplement but MUST NOT replace structured meaning.

Any summary, Knowledge Object, or Consumer Package projection MUST preserve applicable unresolved disclosures and links to fuller records, identify transformations or aggregation, and preserve materially conflicting positions. A projection MUST NOT convert missing information into certainty or treat confidence, completeness, eligibility, schema validity, or package validation as truth or approval.

## 15. Canonical payload obligations

This section defines shared minimums and ownership boundaries. Detailed payload fields, state machines, and validation remain in later subsystem contracts.

### 15.1 Source Artifact

The Ingestion-owned payload MUST preserve authorized source content or an explicit policy-permitted absence, acquisition context, authorization context, source-specific representation information needed for review, integrity activity, omissions, and limitations.

Retained content is immutable. Correction or replacement creates linked versions or records. Policy deletion follows section 16.

### 15.2 Knowledge Candidate

The Extraction-owned payload MUST represent one proposed knowledge unit, cite one or more exact source regions, identify applicable classification context and versions, and preserve extraction provenance, exclusions, errors, truncation, and incomplete results.

A candidate is distinct from its source, Verification Record, and Knowledge Object. Automated confidence and classification do not establish truth or approval.

### 15.3 Verification Record

Each Verification Record represents one append-only verification case and binds to one or more exact Knowledge Candidate versions evaluated together under one declared scope.

The payload MUST preserve each evaluation activity, method/version, evaluator, evidence, time, limitation, and a separate outcome for every candidate. Conflicts, incomplete evidence, dissent, and uncertainty remain visible.

Eligibility MUST identify the exact ACMP action it permits, such as creation or update of a Knowledge Object. Eligibility MUST NOT be encoded as universal truth, general organizational approval, retrieval authority, downstream acceptance, or receiver governance.

Automated evaluation MAY inform eligibility but cannot satisfy a human-decision requirement. Reevaluation, amendment, or supersession creates linked history.

### 15.4 Knowledge Object

Each Knowledge Object represents one coherent, declared governed knowledge unit and uses immutable exact versions.

The payload MAY combine multiple exact candidate versions only when they share the declared unit scope and every contribution remains separately traceable. Creation or update requires an applicable Verification eligibility outcome for that exact action.

An update retains `logical_id` only while subject, scope, and meaning remain the same governed unit. A material change creates a new `logical_id` and an explicit derivation, replacement, or supersession edge.

Every contributing candidate, Verification Record, human decision, disclosure, and source lineage MUST remain linked. Unresolved conflict remains visible. No in-place overwrite or persistent Verified Knowledge object is permitted.

### 15.5 Reference Record

The Reference-owned payload MUST represent resolvable citation, lineage, historical-edge, normalization, or resolution evidence without becoming an alternate source store or replacing originating provenance.

A resolvable reference proves neither truth nor authorization.

### 15.6 Workflow Execution Record

Each Workflow Execution Record represents one declared workflow invocation. Its Automation-owned payload MUST identify the exact workflow definition/version, initiator, scope, exact inputs, authority context, linked operations and provenance, append-only execution events, attempts, gates, failures, partial results, retries, resumptions, and compensating operations.

A human gate is satisfied only by an applicable, unexpired human decision whose scope expressly permits the action. Automation MUST NOT infer, broaden, or manufacture approval.

Each retry is a new linked attempt. An idempotency key MUST be scoped to workflow definition, operation, exact inputs, and relevant authority. Changed input or authority requires a new scope. ACMP does not promise exactly-once execution. Duplicate, indeterminate, and partially completed outcomes remain visible. Compensation is a new operation and does not erase history.

### 15.7 Consumer Package

Each Consumer Package is immutable and independently requested. The Packaging-owned payload MUST contain its package manifest and identify package type/profile/version, intended consumer, selection scope, exact selected object and version IDs, integrity/schema evidence, inclusion and exclusion context, transformations, lineage, disclosures, reproducibility limits, and materialization mode for every item.

Allowed materialization modes are `embedded`, `acmp_reference`, and `external_pointer`, subject to the exact package profile. References bind exact versions. Embedded transformations retain original links and separate integrity evidence.

Unresolved or inaccessible references are allowed only when the profile permits them and the limitation is explicit. Package validation does not imply truth, approval, compatibility, successful import, or downstream acceptance.

Receiver-reported acknowledgment, rejection, partial import, or failure is append-only handoff evidence. It does not mutate the package or manufacture receiver acceptance.

## 16. Retention, deletion, and redaction

Retention and deletion authority remain external. ACMP MUST NOT define retention periods, decide deletion eligibility, or grant deletion authority.

When permitted, a deletion or redaction event identifies:

- exact external policy and version or authority reference;
- authorized actor or process;
- affected logical records, exact versions, or regions;
- requested and effective times;
- action type;
- scope and outcome;
- known limitations;
- categories of residual evidence permitted by policy.

Only policy-permitted minimum evidence may survive. Tombstones, edges, selectors, hashes, identifiers, reasons, and policy details MUST be omitted or minimized when policy prohibits them.

A reference MUST NOT redirect to substitute content. When permitted, resolution returns explicit deletion, redaction, or unavailability. If no target identifier or event detail may remain, the referring record retains only the least informative compliant marker—or no residual evidence—and discloses the resulting lineage limitation where allowed.

## 17. Versions, profiles, compatibility, and extensions

Protocol, schema, classification-registry, profile, transformation, validation-ruleset, and subsystem-contract versions are distinct. A record MUST identify each one that governs its interpretation.

Published schemas and versioned definitions are immutable. Compatibility MUST be explicitly declared and MUST NOT be inferred from version numbering, matching major versions, schema validity, or ignored unknown fields.

Profiles MUST:

- have an immutable absolute profile ID and exact version;
- identify the base schema and version;
- declare whether they are required or optional;
- declare compatibility and migration rules;
- add constraints without weakening or redefining core semantics.

Extensions MUST use owner-controlled namespaces and immutable versioned definitions. Unknown optional extension content MAY be processed only when core meaning remains unambiguous and the content is preserved for round-tripping. An unsupported required extension produces `unsupported`, not a partial success disguised as conformance.

Breaking semantic changes require a new contract or profile version and documented migration rules. Compatible additions still require a published compatibility declaration. Deprecation does not invalidate prior records or silently relabel them.

Unsupported versions MUST be quarantined without reinterpretation. A migration preserves the original, creates a separately identified transformed representation, records complete provenance and disclosures, and reports failure or partial outcome without replacing the original.

## 18. Schema catalog and module map

Machine schemas remain future governed work. When authorized, the prose contract maps to these proposed modules:

| Module | Intended coverage |
| --- | --- |
| `acmp-envelope` | Top-level form, object registry, common envelope, presence/absence |
| `acmp-identity` | IDs, issuers, external-ID mappings |
| `acmp-time-actor-authority` | Time, actor, attribution, authority, human decisions |
| `acmp-integrity-contract` | Contract identity, profile identity, detached and component integrity bindings |
| `acmp-citation-reference` | Citations, selectors, resolution results, resolver hints |
| `acmp-lifecycle-lineage` | Lifecycle events, historical relationships, edge registry |
| `acmp-provenance` | Operation events, inputs/outputs, outcomes, ordering |
| `acmp-disclosure` | Uncertainty, conflict, omission, redaction, limitation |
| `source-artifact` | Ingestion-owned Source Artifact payload |
| `knowledge-candidate` | Extraction-owned Knowledge Candidate payload |
| `verification-record` | Verification-owned case, evaluations, decisions, eligibility |
| `knowledge-object` | Knowledge-owned governed unit and version behavior |
| `reference-record` | Reference-owned resolution and edge payload |
| `consumer-package` | Packaging-owned manifest and handoff evidence |
| `workflow-execution-record` | Automation-owned invocation, gates, attempts, retries |
| `acmp-validation-report` | Diagnostics and conformance evidence as an owned supporting structure |

The catalog MUST bind every canonical schema ID and exact version to integrity-verified content. Location changes MUST NOT change schema identity. Catalog trust policy and distribution are later security and operational decisions.

## 19. Validation and conformance evidence

### 19.1 Validation layers

Validation reports these layers independently:

1. `representation_integrity`;
2. `structural_schema`;
3. `profile_extension`;
4. `object_semantics`;
5. `referential_lineage`;
6. `subsystem_constraints`.

Each layer result is one of `passed`, `failed`, `indeterminate`, `unsupported`, or `not_evaluated`.

### 19.2 Diagnostics

Every diagnostic MUST include:

- stable diagnostic code;
- severity;
- validation layer;
- exact instance path;
- governing schema or rule identity and version;
- affected `logical_id` and `version_id` when resolvable;
- human-readable explanation;
- supporting evidence and related diagnostics when applicable.

Warnings MUST NOT satisfy failed requirements or conceal unevaluated validation.

### 19.3 Conformance evidence

A validation report MUST identify validator and version, ruleset versions, schemas and profiles used, input integrity binding, validation time, layers performed, complete results, and every layer or dependency not evaluated.

An overall result MUST NOT be `passed` if any required layer failed, is unsupported, or was not evaluated. `indeterminate` MUST remain distinct from success and failure.

## 20. Conformance fixture plan

Later machine-schema work MUST include:

- positive and negative fixtures for every canonical kind and shared primitive;
- rejection of plain `null` where structured absence is required;
- explicit unavailable, unknown, inapplicable, and redacted cases;
- UUIDv7 lexical, uniqueness, reuse, external-mapping, and collision-quarantine cases;
- exact-version citation and selector-resolution cases;
- integrity mismatch and resolver-failure cases without fallback;
- provenance cases with complete, partial, failed, and unknown outcomes;
- correction, replacement, rejection, exclusion, reprocessing, supersession, reconciliation, deletion, and redaction history cases;
- concurrent-successor and rebuildable-current-state cases;
- human-authority cases proving automation cannot satisfy a human gate;
- Verification cases with multiple candidates and separate outcomes;
- Knowledge Object create, update, new-logical-identity, and conflict-preservation cases;
- extension round-trip and unsupported-required-profile cases;
- migration preservation and quarantine cases;
- Consumer Package selection, embedding, reference, unresolved-target, disclosure, and handoff cases;
- Workflow retry, duplicate, indeterminate, partial, and compensation cases;
- structural-versus-semantic-versus-referential failure distinctions;
- UTF-8, no-BOM, final-newline policy for repository artifacts, link, catalog, generator-manifest, and idempotence checks.

## 21. RAG-readiness boundary

This shared contract makes later RAG-ready packaging possible without making RAG ACMP's universal storage model.

It provides stable record kinds, portable logical and exact-version IDs, source-region citations, provenance, scoped Verification outcomes, immutable Knowledge Objects, structured conflict and limitations, typed lineage, layered validation, and reproducible Consumer Package manifests.

A later RAG Consumer Package profile may define chunking, embeddings, retrieval metadata, consumer limits, index deletion behavior, and materialization rules. None are defined or approved here. Migration and RAG packages remain independently requested and are not required as a pair.

## 22. Explicit non-claims and exclusions

This specification does not:

- establish truth, perfect provenance, completeness, human approval, organizational reliance, or downstream acceptance;
- create source authorization, retention authority, deletion authority, or receiver governance;
- make Technical access evidence of authority;
- create a persistent Verified Knowledge object;
- make Reference authoritative for originating provenance;
- make Automation authoritative for subsystem meaning, eligibility, package selection, or human decisions;
- define provider adapters, named integrations, storage, databases, APIs, transactions, deployment, performance, or runtime implementation;
- define a RAG profile, embedding model, vector database, chunking strategy, or retrieval policy;
- define an ACMP/KGI identity mapping, compatibility contract, acknowledgment rule, or lifecycle propagation;
- populate `docs/schemas/`, integrate a generator, modify ACMP, merge a branch, or approve machine schemas.

## 23. D01-D18 traceability

| Approved decision | Implemented in this draft |
| --- | --- |
| D01 — object registry | Sections 3, 5, and 15 |
| D02 — envelope and presence | Sections 4, 6, and 7 |
| D03 — identity and uniqueness | Sections 6 and 8 |
| D04 — citations and resolution | Sections 10 and 11 |
| D05 — time, actor, authority, decisions | Section 9 |
| D06 — lifecycle events | Section 12.1 |
| D07 — historical relationships | Sections 12.1 and 12.2 |
| D08 — provenance events | Section 13 |
| D09 — edge registry | Sections 11, 12.2, and 15.5 |
| D10 — Verification cases and eligibility | Sections 9.4 and 15.3 |
| D11 — disclosures and projection | Sections 7 and 14 |
| D12 — Knowledge Object identity and updates | Section 15.4 |
| D13 — serialization, schema identity, integrity | Sections 4 and 10 |
| D14 — compatibility and extensions | Section 17 |
| D15 — validation and conformance | Sections 19 and 20 |
| D16 — Consumer Package manifests | Section 15.7 |
| D17 — retention and deletion evidence | Section 16 |
| D18 — workflows, gates, retries, idempotency | Section 15.6 |

## 24. Review findings and proposed interpretations

The following items are made explicit for owner review because they convert approved semantics into concrete prose vocabulary:

1. The seven proposed `object_kind` tokens and all field/token spellings in this document become canonical only if this prose specification is approved.
2. Supporting-structure IDs use the UUIDv7 lexical form and cannot collide with existing ACMP IDs, but do not create additional canonical kinds.
3. Exact-full-record byte digests use a detached integrity binding to avoid an impossible self-referential hash. In-record digests must declare narrower coverage.
4. Selector coordinates use exclusive ends by default; `byte_range` uses a zero-based start plus length; JSON structured paths use JSON Pointer.
5. The shared edge table fixes meanings and directions, while final source/target kind constraints, cardinality, cycle rules, and inverses remain in the separately reviewed Reference contract.
6. This specification defines shared payload obligations but does not finalize subsystem field sets, status vocabularies, transitions, or processing rules.

No other exception to D01-D18 is proposed.

## 25. Approval and next gate

Owner approval of this exact draft would approve the shared prose semantic contract and its proposed interpretations. It would authorize a later governed ACMP integration proposal and dependency-ordered subsystem contract work.

Approval would still not authorize:

- direct modification of ACMP in the same approval action;
- machine-schema creation or population of `docs/schemas/`;
- runtime implementation;
- a RAG Consumer Package profile;
- modification of GACP `main`;
- any branch merge.

Any amendment must identify the affected section. Unchanged sections may remain approved without reopening D01-D18.
