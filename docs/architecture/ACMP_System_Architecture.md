# ACMP System Architecture

## Status

Authoritative conceptual architecture baseline for ACMP version `0.1.0`.
Accepted ADRs define the current decisions. This document does not establish a
serialized schema or claim that implementation exists.

## System Purpose

ACMP transforms externally authorized knowledge-bearing source material into
preserved evidence, reviewable knowledge, recorded verification decisions, and
independently requested consumer packages.

ACMP migrates knowledge, not conversations.

## Specification and Repository Domains

Protocol and Roadmap are not runtime processing components.

- **Protocol** defines shared object contracts, minimum metadata, identity,
  lifecycle, versioning, compatibility, and cross-subsystem invariants.
- **Roadmap** records approved sequencing, dependencies, and future work.

Runtime capabilities must conform to Protocol. Roadmap entries do not by
themselves authorize implementation or create Protocol dependencies.

## Runtime Capability Boundaries

| Capability | Responsibility | Primary conceptual output |
| --- | --- | --- |
| Ingestion | Accept externally authorized sources, preserve retained content, and record acquisition provenance and limitations. | Source Artifact |
| Extraction | Produce reviewable candidates, versioned classifications, and traceable exclusions without changing source content. | Knowledge Candidate |
| Verification | Record evaluation activity, evidence, uncertainty, conflict, and human decisions concerning candidates. | Verification Record |
| Knowledge | Create or update Knowledge Objects from eligible candidates while retaining decision and source lineage. | Knowledge Object |
| Reference | Own durable identifiers, resolvable citations, cross-object lineage, and historical relationships. | Reference Record |
| Automation | Coordinate approved work without defining package semantics or bypassing gates. | Workflow execution record |
| Packaging | Select and assemble one or more independently requested consumer packages with manifests and lineage. | Consumer Package |

Subsystem-specific fields, states, transitions, validation, and processing
belong in subsystem specifications. Conceptual output names do not imply an
approved persistence model.

## Conceptual Processing Relationships

```text
Externally authorized sources
    |
    v
Ingestion -> immutable retained Source Artifacts
    |
    v
Extraction -> Knowledge Candidates and traceable classifications/exclusions
    |
    v
Verification -> Verification Records and human decisions
    |
    v
Knowledge -> eligible Knowledge Objects
    |
    v
Packaging -> independently requested Consumer Packages

Reference supplies durable identity, citations, lineage, and history.
Automation may coordinate runtime capabilities subject to Protocol gates.
```

There is no separate persistent “Verified Knowledge” object in this baseline.
Verification Records document evaluation and human decisions about Knowledge
Candidates. An eligible candidate may create or update a Knowledge Object;
“Verified Knowledge” describes a conceptual state only.

## Source Preservation and Authorization

Retained Source Artifact content is immutable. Corrections and replacements
create linked artifacts or versions. Deletion occurs only under an externally
authorized retention policy, and ACMP retains only deletion-event metadata
permitted by that policy.

ACMP accepts any externally authorized knowledge-bearing source. Authorization
comes from the user, organization, or applicable governance policy, not from
ACMP. Missing authority evidence or source limitations must remain explicit.

## Provenance and Reference Responsibilities

Each originating capability records provenance created by its operations.
Reference owns durable identifiers, resolvable citations, cross-object lineage
links, and historical relationships. Reference may index or normalize
originating provenance but cannot silently replace it.

ACMP records every known input, transformation, version, verification activity,
human decision, and package-selection context. It does not claim complete or
perfect provenance when evidence is missing or uncertain.

## Packaging and Automation

Packaging is separate from Automation. Packaging defines the meaning,
selection scope, intended consumer, lineage, manifest, disclosure, approval,
reproducibility, and handoff obligations of a Consumer Package. Automation may
coordinate Packaging but cannot define those semantics or bypass selection,
verification, or human-approval requirements.

A request may produce one or more Consumer Packages independently. Migration
and RAG packages are not required as a pair.

## Architectural Boundaries

ACMP ends at an inspectable consumer handoff for each Consumer Package. ACMP
remains responsible for its Source Artifacts, migration-scoped verification,
portable Knowledge Objects, lineage, package construction, and handoff
evidence. A receiving system remains responsible for its own acceptance,
retained representation, organizational authority, retrieval authorization,
and downstream governance.

KGI is a separate, independently usable project. It may be supported in the
future as an optional downstream consumer, but it is not an ACMP dependency
and no ACMP–KGI interface is established by this architecture.

ACMP owns its recorded preservation, transformation, verification, identity,
lineage, selection, and packaging activities. It does not own source-platform
behavior, grant source authorization, establish truth beyond evidence and
human decisions, or govern a consumer after handoff.

Named integrations remain adapter-based Roadmap candidates until individually
approved. Discussion alone does not make a platform a Protocol dependency.

## Architectural Invariants

1. Retained Source Artifact content is immutable except for externally
   authorized policy deletion, with only permitted deletion-event metadata
   retained.
2. Corrections, replacements, transformations, and exclusions are linked and
   traceable without rewriting preserved source.
3. Known provenance is recorded; missing and uncertain lineage stays visible.
4. Human authority is explicit and distinguishable from automated evaluation.
5. Packaging and Automation remain separate capability boundaries.
6. Consumer packages are independently requested and identify type, intended
   consumer, selection scope, lineage, and limitations.
7. Shared approved contracts and schemas precede dependent implementation.
8. Conceptual descriptions, draft proposals, and approved normative schemas
   remain distinguishable.

## Related Specifications and Decisions

- [Protocol](../specifications/01_protocol.md)
- [Ingestion](../specifications/02_ingestion.md)
- [Extraction](../specifications/03_extraction.md)
- [Verification](../specifications/04_verification.md)
- [Knowledge Model](../specifications/05_knowledge_model.md)
- [Automation](../specifications/06_automation.md)
- [Reference](../specifications/07_reference.md)
- [Roadmap](../specifications/08_roadmap.md)
- [Packaging](../specifications/packaging.md)
- [Accepted architecture decisions](decisions/ADR-0002-source-preservation-and-lineage.md)
- [Shared Data Schema Specification](../specifications/data_schema.md)
