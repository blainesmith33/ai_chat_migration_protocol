# ADR-0005: Consumer Package Semantics

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** Independent consumer-package requests and required context

## Context

Different consumers may need different selections and disclosures. Requiring
Migration and RAG outputs as a pair would add a package relationship that the
architecture does not require and could obscure the authority, scope, and
limitations of each request.

## Decision

Packaging may generate one or more independently requested consumer packages.
Each package identifies its type, intended consumer, selection scope, and
lineage. Migration and RAG packages are not required as a pair.

## Consequences

- A package request can be evaluated and fulfilled independently of other
  package types.
- Every package exposes its own selection context, lineage, conflicts,
  uncertainty, limitations, verification, and human-approval scope.
- Package generation does not grant source authorization or make selected
  content true beyond available evidence and recorded decisions.
- Automation may coordinate independent requests but cannot redefine their
  semantics or bypass their gates.
- Serialized formats, provider-specific outputs, and implementation technology
  remain undecided.

## Affected Specifications

- [Protocol](../../specifications/01_protocol.md)
- [Automation](../../specifications/06_automation.md)
- [Reference](../../specifications/07_reference.md)
- [Roadmap](../../specifications/08_roadmap.md)
- [Packaging](../../specifications/packaging.md)

## Non-Authoritative Decision Input

The preserved draft `ACMP_System_Archetecture.md` was available only as
non-authoritative decision input. This ADR and the indexed authoritative
documents govern the decision; the draft remains outside the generator
manifest and unchanged.
