# ADR-0006: Source and Integration Independence

- **Status:** Accepted
- **Date:** 2026-07-31
- **Decision scope:** External source authorization and named integration status

## Context

ACMP needs to handle varied knowledge-bearing sources without treating itself
as the authority that permits access. It also needs to discuss possible
integrations without turning examples or candidates into mandatory Protocol
dependencies.

## Decision

ACMP accepts any externally authorized knowledge-bearing source. Authorization
comes from the user, organization, or applicable governance policy—not from
ACMP itself.

Named integrations remain adapter-based Roadmap candidates until individually
approved. No named platform becomes a Protocol dependency merely because it
has been discussed.

## Consequences

- Source intake records available authorization context and limitations without
  claiming authority ACMP does not possess.
- Missing, uncertain, expired, or scope-limited authorization context remains
  visible for human or governance review.
- Source and consumer adapters preserve platform independence.
- Each named integration requires an explicit approval defining its scope and
  applicable contracts.
- Roadmap discussion is not implementation approval and does not silently
  change Protocol.

## Affected Specifications

- [Protocol](../../specifications/01_protocol.md)
- [Ingestion](../../specifications/02_ingestion.md)
- [Extraction](../../specifications/03_extraction.md)
- [Automation](../../specifications/06_automation.md)
- [Roadmap](../../specifications/08_roadmap.md)
- [Packaging](../../specifications/packaging.md)

## Non-Authoritative Decision Input

The preserved draft `ACMP_System_Archetecture.md` was available only as
non-authoritative decision input. This ADR and the indexed authoritative
documents govern the decision; the draft remains outside the generator
manifest and unchanged.
