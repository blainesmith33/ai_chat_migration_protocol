# AI Chat Migration Protocol

Version: `0.1.0`

## Mission

ACMP is a knowledge migration and transformation system.

ACMP migrates knowledge, not conversations.

Its purpose is to ingest AI conversations and other knowledge sources,
preserve original material, extract meaningful knowledge, verify
information, and produce structured knowledge packages for migration and
retrieval-augmented generation (RAG) systems.

## Purpose

Knowledge accumulated in AI conversations and other source systems is often
difficult to move, verify, trace, or reuse. ACMP defines a protocol and a
modular system boundary for transforming that material into governed,
traceable migration outputs without treating a transcript as the final unit
of knowledge.

ACMP is responsible for the migration path from preserved source material to
reviewable knowledge packages. It does not make AI-generated statements
authoritative, replace human judgment, or define the governance model of a
downstream knowledge platform.

## Design Principles

1. **Preserve before transforming.** Original source material remains
   available and identifiable.
2. **Migrate knowledge, not interface history.** Conversations are inputs;
   meaningful, structured knowledge is the migration objective.
3. **Humans retain authority.** Automated extraction and scoring inform
   review but do not grant approval.
4. **Trace every result.** Knowledge outputs retain lineage to source
   artifacts, extraction activity, verification, and packaging.
5. **Remain platform-independent.** Source adapters and package formats are
   separated from any single AI provider or target system.
6. **Prefer deterministic evidence.** Hashes, manifests, versioned rules, and
   explicit states make migrations auditable and repeatable.
7. **Define architecture before implementation.** Protocol boundaries and
   decisions are documented before code or schemas are introduced.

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
scripts/       Future repository and migration tools
migrations/    Future ACMP storage or protocol migrations
```

No implementation or schema is established by this initial bootstrap.

## Documentation Index

- [System Architecture](docs/architecture/ACMP_System_Architecture.md)
- [Technical Architecture](docs/architecture/ACMP_Technical_Architecture.md)
- [Protocol](docs/specifications/01_protocol.md)
- [Ingestion](docs/specifications/02_ingestion.md)
- [Extraction](docs/specifications/03_extraction.md)
- [Verification](docs/specifications/04_verification.md)
- [Knowledge Model Placeholder](docs/specifications/05_knowledge_model.md)
- [Automation Placeholder](docs/specifications/06_automation.md)
- [Reference Placeholder](docs/specifications/07_reference.md)
- [Roadmap](docs/specifications/08_roadmap.md)
- [ADR-0001: Repository Structure](docs/architecture/decisions/ADR-0001-repository-structure.md)

## Current Development Status

**Architecture defined. Implementation not yet started.**

Version `0.1.0` establishes the initial documentation foundation. The
Knowledge Model, reference model, automation design, concrete schemas,
technology choices, and implementation remain future work.

Knowledge Governance Infrastructure (KGI) is a separate system requiring a
later evidence-based comparison. This bootstrap does not merge ACMP and KGI
concepts or assign responsibilities between them.
