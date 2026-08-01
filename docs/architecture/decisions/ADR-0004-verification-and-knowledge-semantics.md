# ADR-0004: Verification and Knowledge Semantics

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** Verification Records, Knowledge Candidates, and Knowledge Objects

## Context

Using “Verified Knowledge” as both a state and an apparent persistent object
creates ambiguity about identity, lifecycle, and authority. ACMP needs to record
evaluation and human decisions without inventing an additional object contract
or suggesting that verification establishes universal truth.

## Decision

ACMP does not currently define a separate persistent “Verified Knowledge”
object. Verification Records document evaluation and human decisions concerning
Knowledge Candidates. Eligible candidates may create or update Knowledge
Objects. “Verified Knowledge” is a conceptual verified state unless a later
approved schema decision establishes a separate object.

## Consequences

- Verification evidence and human decisions remain distinct records with their
  own scope and limitations.
- Candidate eligibility may lead to Knowledge Object creation or update without
  erasing candidate or decision history.
- Automated evaluation, evidence presence, or confidence cannot be mistaken for
  human approval.
- Documentation and future schemas must not introduce a persistent “Verified
  Knowledge” object without a later approved decision.
- This decision defines semantics only; Knowledge and Verification fields,
  states, transitions, and schemas remain unapproved.

## Affected Specifications

- [Protocol](../../specifications/01_protocol.md)
- [Verification](../../specifications/04_verification.md)
- [Knowledge Model](../../specifications/05_knowledge_model.md)
- [Reference](../../specifications/07_reference.md)
- [Packaging](../../specifications/packaging.md)

## Non-Authoritative Decision Input

The preserved draft `ACMP_System_Archetecture.md` was available only as
non-authoritative decision input. This ADR and the indexed authoritative
documents govern the decision; the draft remains outside the generator
manifest and unchanged.
