# ACMP Automation Specification

## Status

Authoritative conceptual boundary. Workflow states, transitions, validation,
execution schemas, and implementation technology remain future approved work.

## Purpose

Automation coordinates repeatable ACMP activity while preserving Protocol,
subsystem, verification, and human-approval boundaries.

## Coordination Scope

Automation may coordinate Ingestion, Extraction, Verification, Knowledge,
Reference, and Packaging. It may record known workflow inputs,
transformations, versions, gate results, human decisions, failures, retries,
and handoffs.

Automation coordinates only approved ACMP capabilities, gates, and handoff
actions. It cannot infer or record a receiving system's governance acceptance,
operate under that system's organizational authority, or modify the
receiver's retained representation without a separately approved interface
and authorization.

Automation does not create source authorization, approve knowledge, invent
missing facts, or conceal uncertainty and incomplete lineage.

## Packaging Boundary

Packaging remains a separate runtime capability and owns Consumer Package
semantics. Automation may request or coordinate Packaging but cannot:

- define package type or intended consumer;
- define selection scope or package meaning;
- weaken manifest, lineage, disclosure, or reproducibility obligations;
- bypass selection, verification, or human-approval requirements;
- assume that Migration and RAG packages must be produced together;
- take ownership of consumer handoff responsibility.

Automation records coordination context; Packaging records the package and its
selection context.

## Gate Enforcement

Automation may enforce an approved gate, but gate execution is not human
approval. Where a human decision is required, the authorized actor, scope,
outcome, and available rationale remain distinct from automated activity.
Missing approval or uncertain authority cannot be inferred or silently filled.

## Provenance and Reference

Automation records provenance created by its operations. Reference owns durable
identifiers, resolvable citations, cross-object lineage, and historical
relationships; it may index or normalize Automation provenance but cannot
silently replace it.

## Boundary

Automation coordinates approved semantics defined elsewhere. Specific workflow
fields, states, transitions, validation, processing, and technology require
later approved specifications and schemas.
