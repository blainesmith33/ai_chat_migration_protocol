# ADR-0003: System Domains and Runtime Boundaries

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** Packaging, Automation, Protocol, Roadmap, and specification ownership

## Context

ACMP documentation must distinguish normative specification domains from
runtime processing capabilities. It must also prevent workflow coordination
from becoming authority over consumer-package meaning or human approval.

Shared contracts require a clear owner while leaving subsystem-specific design
within each capability boundary. These distinctions must remain transparent
without implying unapproved implementation detail.

## Decision

Packaging remains separate from Automation. Automation may coordinate
Packaging but cannot define package semantics or bypass selection,
verification, or human-approval requirements.

Protocol and Roadmap are specification and repository domains, not runtime
processing components. Protocol defines normative contracts that runtime
capabilities must follow; Roadmap records sequencing and future work.

Protocol defines shared object contracts, minimum metadata, identity rules,
lifecycle semantics, versioning, compatibility, and cross-subsystem invariants.
Subsystem-specific fields, states, transitions, validation, and processing
remain in their specifications.

## Consequences

- Runtime diagrams and plans no longer present Protocol or Roadmap as deployed
  processing components.
- Packaging retains responsibility for package meaning and selection boundaries;
  Automation retains coordination responsibility only.
- Human approval and verification gates cannot be weakened by orchestration.
- Shared semantics remain consistent while subsystem details can evolve through
  their own approved specifications.
- Conceptual boundaries do not claim that schemas or implementations exist.

## Affected Specifications

- [Protocol](../../specifications/01_protocol.md)
- [Automation](../../specifications/06_automation.md)
- [Roadmap](../../specifications/08_roadmap.md)
- [Packaging](../../specifications/packaging.md)
- [System Architecture](../ACMP_System_Architecture.md)
- [Technical Architecture](../ACMP_Technical_Architecture.md)

## Non-Authoritative Decision Input

The preserved draft `ACMP_System_Archetecture.md` was available only as
non-authoritative decision input. This ADR and the indexed authoritative
documents govern the decision; the draft remains outside the generator
manifest and unchanged.
