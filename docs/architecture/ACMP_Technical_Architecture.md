# ACMP Technical Architecture

## Status

Authoritative technical boundary for ACMP version `0.1.0`. It defines contract
and capability separation without selecting implementation technologies or
establishing a serialized data schema.

## Domain Separation

ACMP distinguishes specification domains from runtime capabilities:

- Protocol is the normative contract domain.
- Roadmap is the sequencing and future-work domain.
- Ingestion, Extraction, Verification, Knowledge, Reference, Automation, and
  Packaging are runtime capability boundaries.

Protocol and Roadmap are not deployable processing components. A physical
implementation may combine capabilities, but it must preserve their approved
responsibility and authority boundaries.

## Contract Responsibilities

Protocol defines shared object contracts, minimum metadata categories,
identity rules, lifecycle semantics, versioning, compatibility, and
cross-subsystem invariants. Each subsystem specification owns its particular
fields, states, transitions, validation, and processing rules.

Conceptual contracts are not serialized schemas. Functionality depending on a
shared contract or schema may be implemented only after that contract or
schema is approved. The shared prose Data Schema Specification was owner-approved on 2026-08-10; executable schemas remain future work.

## Conceptual Records

| Record concept | Boundary |
| --- | --- |
| Source Artifact | Immutable retained content plus authorized acquisition context and known limitations |
| Knowledge Candidate | Proposed knowledge plus extraction provenance and classification context |
| Verification Record | Evaluation activity, evidence references, source fidelity, extraction quality, disclosed uncertainty, conflict, human decisions, and eligibility for an authorized ACMP output |
| Knowledge Object | Portable ACMP knowledge created or updated from eligible candidates; not permanent organizational truth or a separate “Verified Knowledge” record |
| Reference Record | Durable identity, resolvable citation, lineage, and historical relationships |
| Workflow execution record | Coordination of ACMP work and gate outcomes without package ownership or inferred KGI acceptance |
| Consumer Package | Independently requested selected content, manifest, lineage, disclosures, and recorded handoff without receiver acceptance or downstream-use decisions |

Shared fields and interchange obligations are defined by the approved prose contract. Executable validation, persistence and subsystem-specific details remain gated.

## Provenance Architecture

Originating capabilities record the provenance their operations create.
Reference owns durable identifiers, resolvable citations, cross-object lineage
links, and historical relationships. It may index or normalize originating
provenance, but it must not silently replace or overstate it.

Every known input, transformation, version, verification activity, human
decision, and package-selection context is recorded. Missing or uncertain
lineage remains explicit; the system does not claim provenance beyond evidence.

## Preservation and Retention Boundary

Retained Source Artifact content is immutable. A correction or replacement is
represented by a linked artifact or version. Deletion is permitted only under
an externally authorized retention policy, and remaining deletion-event
metadata is limited to what that policy permits.

This boundary does not prescribe storage technology or a retention schedule.
ACMP records the authorization and limitations available to it rather than
creating external authority.

## Packaging and Coordination

Packaging owns Consumer Package semantics. Automation may request or coordinate
Packaging through approved contracts, but cannot redefine selection, manifest,
lineage, disclosure, verification, approval, reproducibility, or handoff
requirements.

Each requested package stands on its own and identifies its type, intended
consumer, selection scope, and lineage. Different package types may be
requested separately; no paired Migration/RAG production rule exists.

## Adapter Independence

Sources and integrations remain behind adapter boundaries. ACMP accepts any
externally authorized knowledge-bearing source that an approved adapter can
represent without concealing limitations. Named integrations remain Roadmap
candidates until individually approved and do not become Protocol dependencies
through discussion.

A KGI adapter, package profile, identity mapping, acknowledgment mechanism,
lifecycle-feedback mechanism, or compatibility contract requires a separate
approved decision and specification.

## Technology and Deployment Deferral

No language, database, framework, queue, workflow engine, provider, serialized
package format, or deployment platform is selected by this architecture.
Local-first operation remains a direction for custody and inspectability, not
an implementation claim.

## Readiness Gate

Before dependent functionality begins:

1. the necessary shared contract and schema must be identified;
2. conceptual text, draft proposals, and approved normative artifacts must be
   labeled distinctly;
3. human approval must be recorded;
4. limitations and unresolved compatibility questions must remain visible.

The shared prose specification is complete and approved. No machine schema in
`docs/schemas/` is created by this adoption.

## Related Documents

- [System Architecture](ACMP_System_Architecture.md)
- [Protocol](../specifications/01_protocol.md)
- [Packaging](../specifications/packaging.md)
- [Roadmap](../specifications/08_roadmap.md)
- [Schema Readiness Gate](decisions/ADR-0007-schema-readiness-gate.md)
- [Shared Data Schema Specification](../specifications/data_schema.md)
