# ADR-0002: Source Preservation and Lineage

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** Source immutability, evidence-bounded provenance, extraction exclusion, and lineage ownership

## Context

ACMP needs a stable evidence boundary while allowing corrections,
re-extraction, review exclusions, and policy-governed deletion. Provenance is
created across multiple operations, so responsibility must remain clear without
implying complete lineage when evidence is missing.

Human and governance authority must remain visible. ACMP cannot create source
authorization, retention authority, or certainty that the available evidence
does not support.

## Decision

Retained Source Artifact content is immutable. Corrections or replacements
create linked artifacts or versions. Deletion occurs only under an externally
authorized retention policy, and ACMP retains only deletion-event metadata
permitted by that policy.

ACMP records all known inputs, transformations, versions, verification
activity, human decisions, and package-selection context. It never claims
provenance beyond available evidence; missing or uncertain lineage remains
explicitly visible.

Extraction classifications are extensible and versioned. Content may be
excluded from a derived output under an identified rule or review decision,
but the preserved source remains unchanged and the exclusion remains
traceable.

Originating subsystems record provenance created by their operations. Reference
owns durable identifiers, resolvable citations, cross-object lineage links, and
historical relationships. Reference may index or normalize originating
provenance but cannot silently replace it. Protocol defines consistency
requirements between them.

## Consequences

- Corrections, replacements, exclusions, and supersession remain auditable
  without rewriting source evidence.
- Retention-policy authority stays external, and remaining deletion metadata is
  constrained by that authority.
- Lineage gaps and uncertainty remain visible rather than being inferred away.
- Reference provides cross-object continuity while originating records retain
  their provenance meaning.
- Human decisions and limitations remain distinguishable from automated
  transformations.

## Affected Specifications

- [Protocol](../../specifications/01_protocol.md)
- [Ingestion](../../specifications/02_ingestion.md)
- [Extraction](../../specifications/03_extraction.md)
- [Verification](../../specifications/04_verification.md)
- [Knowledge Model](../../specifications/05_knowledge_model.md)
- [Reference](../../specifications/07_reference.md)
- [Packaging](../../specifications/packaging.md)

## Non-Authoritative Decision Input

The preserved draft `ACMP_System_Archetecture.md` was available only as
non-authoritative decision input. This ADR and the indexed authoritative
documents govern the decision; the draft remains outside the generator
manifest and unchanged.
