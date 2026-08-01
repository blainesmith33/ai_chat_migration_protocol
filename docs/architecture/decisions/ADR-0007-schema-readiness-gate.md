# ADR-0007: Schema Readiness Gate

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** Approval prerequisites for contract- and schema-dependent implementation

## Context

Conceptual object descriptions do not provide the precision needed for
dependent implementations. Draft proposals can support review but must not be
mistaken for approved normative schemas. Beginning dependent functionality too
early would make accidental implementation choices authoritative and obscure
unresolved limitations.

## Decision

Approved shared contracts and schemas are required before implementing
functionality that depends upon them. Conceptual descriptions, draft schema
proposals, and approved normative schemas must remain distinguishable. The Data
Schema Specification is required work and must not be represented as completed
until approved.

## Consequences

- Dependent implementation waits for explicit human approval of the required
  shared contract and schema.
- Documentation labels conceptual, draft, and approved normative artifacts
  distinctly.
- Missing fields, compatibility questions, validation rules, and limitations
  stay visible during review.
- The accepted architecture baseline does not complete or imply the Data Schema
  Specification.
- No data-schema document is created by this decision.

## Affected Specifications

- [Protocol](../../specifications/01_protocol.md)
- [Ingestion](../../specifications/02_ingestion.md)
- [Extraction](../../specifications/03_extraction.md)
- [Verification](../../specifications/04_verification.md)
- [Knowledge Model](../../specifications/05_knowledge_model.md)
- [Automation](../../specifications/06_automation.md)
- [Reference](../../specifications/07_reference.md)
- [Roadmap](../../specifications/08_roadmap.md)
- [Packaging](../../specifications/packaging.md)
- [Technical Architecture](../ACMP_Technical_Architecture.md)

## Non-Authoritative Decision Input

The preserved draft `ACMP_System_Archetecture.md` was available only as
non-authoritative decision input. This ADR and the indexed authoritative
documents govern the decision; the draft remains outside the generator
manifest and unchanged.
