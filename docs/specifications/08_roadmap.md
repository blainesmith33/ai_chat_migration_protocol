# ACMP Roadmap

## Status

Authoritative sequencing and future-work domain for version `0.1.0`. Roadmap is
not a runtime component. An entry records intent or dependency; it does not by
itself approve implementation, a named integration, or a Protocol dependency.

## Completed Architecture Work

- documentation-first repository structure established;
- owner-approved architecture decision baseline D1-D12 recorded;
- Protocol and runtime capability boundaries clarified;
- Packaging conceptual boundary specified;
- schema readiness gate accepted;
- ACMP–KGI responsibility boundary established by ADR-0008.

“Completed” here refers only to the listed specification work, not runtime
functionality.

## Required Specification Work

### Data Schema Specification

The [shared prose Data Schema Specification](data_schema.md) was approved on 2026-08-10 following D01–D18 approval. Machine-readable schemas and dependent subsystem contracts remain gated. The accepted minimum ingestion plan selects Python, uv, a pinned Draft 2020-12 validator and offline tag URI identifiers; real pilot scope and retention remain unresolved.

### Subsystem Contracts

Define and approve subsystem-specific fields, states, transitions, validation,
and processing where implementation depends on them. Shared identities,
metadata, lifecycle, versioning, compatibility, and cross-subsystem invariants
must remain consistent with Protocol.

### Conformance, Security, and Retention

Define conformance expectations, threat and data-handling requirements, and
interfaces to externally authorized retention policies without transferring
human or governance authority to ACMP.

## Implementation Sequence

Implementation may begin only when its dependent shared contracts and schemas
are approved. Candidate work includes bounded Ingestion, Extraction,
Verification, Knowledge, Reference, Automation, and Packaging capabilities.
Roadmap order does not waive verification, selection, or human-approval gates.

## Integration Candidates

Named integrations remain adapter-based candidates until each is individually
approved. Discussion, examples, or roadmap placement do not make a platform a
Protocol dependency. Approval must identify scope, authority, limitations, and
applicable contracts.

Any KGI integration remains optional future work requiring a separate approved
adapter, interface, compatibility, and implementation decision.

## Package Evolution

Future package types may be proposed independently for particular consumers.
Migration and RAG packages are not required as a pair. Serialized formats,
provider-specific packages, and implementation technologies require separate
approval and are not selected by the current Packaging specification.

## Roadmap Controls

Every item must preserve human authority and transparent limitations. The
Roadmap records sequencing and future work; accepted ADRs and approved
specifications establish normative requirements.
