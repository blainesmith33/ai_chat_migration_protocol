# ACMP Verification Specification

## Status

Initial conceptual specification. Final state names, transition rules,
evidence schemas, and reviewer permissions remain future design work.

## Verification Mission

Verification evaluates Knowledge Candidates against source material,
supporting evidence, conflicts, and human judgment before knowledge is
eligible for migration packaging.

## Verification Lifecycle

The conceptual lifecycle is:

1. candidate enters verification;
2. source lineage and extraction context are inspected;
3. evidence is associated and evaluated;
4. conflicts, uncertainty, and missing context are recorded;
5. an authorized human records a decision;
6. later evidence may trigger re-review or supersession without erasing
   history.

## Evidence Tracking

Evidence records should identify:

- the candidate being evaluated;
- source artifact or external evidence reference;
- the claim or aspect supported, contradicted, or contextualized;
- provenance and acquisition context;
- reviewer or automated process that associated the evidence;
- limitations, access constraints, and relevant timestamps.

Evidence presence does not itself imply approval.

## Approval States

The initial protocol requires conceptual states that distinguish at least:

- **Pending:** not yet reviewed;
- **In Review:** actively being evaluated;
- **Needs Clarification:** insufficient context or unresolved questions;
- **Approved:** accepted by an authorized human for the stated scope;
- **Rejected:** not accepted for migration;
- **Superseded:** replaced by a later reviewed result while history remains.

These labels are provisional protocol vocabulary, not a finalized enum or
database schema. Approval scope and authority must be recorded.

## Human Review Boundaries

Only an authorized human may grant approval. Automation may collect evidence,
identify conflict, recommend routing, or prepare a decision interface. It may
not impersonate a reviewer or transform confidence into approval.

High-risk or sensitive knowledge may require additional reviewers or a target
system's governance process. Those policies remain outside this initial
specification.

## Conflict Handling

Conflicting candidates or evidence must remain visible. The verification
record should preserve:

- the competing statements;
- evidence and lineage for each;
- whether the conflict is factual, temporal, contextual, or unresolved;
- the human decision and rationale, if one is made;
- the scope and date of that decision.

A package must not present unresolved conflict as settled knowledge without
an explicit policy and disclosure.

## Verification Boundary

Verification records evidence and authority. It does not define the final
Knowledge Model, downstream governance, or consumer behavior.
