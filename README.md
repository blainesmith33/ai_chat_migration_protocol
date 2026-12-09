# AI Chat Migration Protocol

Version: `0.1.0`

## Mission

ACMP is a knowledge migration and transformation system.

ACMP migrates knowledge, not conversations.

It accepts externally authorized knowledge-bearing sources, preserves source
material, extracts reviewable knowledge, records verification and human
decisions, and produces independently requested consumer packages with
traceable limitations.

## Authority and Scope

Source authorization comes from the user, organization, or applicable
governance policy. ACMP records the authorization context available to it; it
does not grant authorization or make source claims authoritative.

ACMP records all known inputs, transformations, versions, verification
activity, human decisions, and package-selection context. Missing or uncertain
lineage remains visible. ACMP never claims provenance beyond the available
evidence.

ACMP and KGI are separate, independently usable systems. ACMP owns migration
and consumer handoff; KGI owns governance of representations it accepts. A
future integration is optional and requires a separate approved contract.

## Design Principles

1. **Preserve source immutably.** Corrections and replacements create linked
   artifacts or versions; they do not rewrite retained source content.
2. **Migrate knowledge, not interface history.** Conversations are possible
   inputs; structured, reviewable knowledge is the migration objective.
3. **Humans retain authority.** Automated extraction and scoring inform
   review but do not grant approval.
4. **Expose evidence limits.** Conflicts, exclusions, missing lineage, and
   uncertainty remain traceable.
5. **Keep boundaries explicit.** Packaging defines consumer-package semantics;
   Automation may coordinate Packaging but does not own those semantics.
6. **Remain platform-independent.** Sources and consumers use adapters; no
   named integration is a Protocol dependency without separate approval.
7. **Gate implementation on approved contracts.** Conceptual descriptions,
   draft schemas, and approved normative schemas remain distinguishable.

## Repository Domains and Runtime Capabilities

Protocol and Roadmap are specification and repository domains, not runtime
processing components. Protocol defines shared normative contracts and
cross-subsystem invariants. Roadmap records sequencing and future work.

The runtime capability boundaries are Ingestion, Extraction, Verification,
Knowledge, Reference, Automation, and Packaging. Subsystem-specific fields,
states, transitions, validation, and processing remain in their respective
specifications.

## Repository Purpose

This repository is the documentation-first home of the ACMP protocol,
architecture, future implementation, tests, configuration, storage
conventions, tooling, and migrations.

```text
docs/          Architecture, specifications, decisions, and future schemas
src/           Future implementation source
tests/         Future verification and conformance tests
storage/       Future local-first storage workspace
configs/       Future non-secret configuration
scripts/       Documentation generation and future repository tools
migrations/    Future ACMP storage or protocol migrations
```

The architecture and shared prose Data Schema Specification are approved. Machine schemas and implementation are not established.

## Documentation Index

- [Documentation index](docs/README.md)
- [System Architecture](docs/architecture/ACMP_System_Architecture.md)
- [Technical Architecture](docs/architecture/ACMP_Technical_Architecture.md)
- [Protocol](docs/specifications/01_protocol.md)
- [Ingestion](docs/specifications/02_ingestion.md)
- [Extraction](docs/specifications/03_extraction.md)
- [Verification](docs/specifications/04_verification.md)
- [Knowledge Model](docs/specifications/05_knowledge_model.md)
- [Automation](docs/specifications/06_automation.md)
- [Reference](docs/specifications/07_reference.md)
- [Roadmap](docs/specifications/08_roadmap.md)
- [Packaging](docs/specifications/packaging.md)
- [Architecture decisions](docs/README.md#architecture-decisions)
- [ADR-0008: ACMP–KGI Responsibility Boundary](docs/architecture/decisions/ADR-0008-acmp-kgi-responsibility-boundary.md)

## Current Development Status

**Architecture decision baseline accepted. Implementation and normative data
schemas are not yet established.**

Version `0.1.0` remains the repository version because no approved versioning
rule requires a change for this documentation baseline.

## Recovered design baseline

- [Shared Data Schema Specification](docs/specifications/data_schema.md)
- [ADR-0009 adoption](docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md)
- [Historical decision and planning evidence](docs/history/README.md)
