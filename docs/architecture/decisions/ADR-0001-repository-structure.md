# ADR-0001: Documentation-First Modular Repository Structure

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** Repository structure and sequencing

## Context

ACMP must preserve lineage and human authority across ingestion,
transformation, verification, and package generation. Beginning with
implementation before protocol boundaries are documented would make those
responsibilities difficult to audit and change safely.

The repository also needs explicit separation between architecture,
specifications, future schemas, implementation, tests, storage,
configuration, scripts, and migrations.

## Decision

ACMP uses a documentation-first modular repository structure.

Architecture and protocol specifications are established before application
implementation or database schema creation. Future implementation is placed
behind subsystem boundaries documented in the architecture. Material
technology, schema, and boundary decisions require additional ADRs.

The initial structure is:

```text
README.md
VERSION
docs/
├── architecture/
│   └── decisions/
├── specifications/
└── schemas/
src/
tests/
storage/
configs/
scripts/
migrations/
```

## Reason

Traceability and architecture clarity are required before implementation.
Documentation-first sequencing makes boundaries reviewable, prevents early
code from becoming accidental architecture, and provides an auditable basis
for later schemas and conformance tests.

## Consequences

### Positive

- Protocol responsibilities can be reviewed before implementation.
- Deferred decisions remain explicit.
- Source, derived records, verification, and packages can receive separate
  contracts.
- Future code and tests have clear repository locations.
- Architecture changes can be recorded through ADRs.

### Trade-offs

- Implementation begins later.
- Initial documents may require revision as evidence and comparisons emerge.
- Empty implementation directories do not prove functional capability.

## Non-Decisions

This ADR does not select a language, framework, database, schema, AI provider,
workflow engine, deployment platform, or ACMP/KGI integration model.

## Related Documents

- [System Architecture](../ACMP_System_Architecture.md)
- [Technical Architecture](../ACMP_Technical_Architecture.md)
- [Protocol](../../specifications/01_protocol.md)
