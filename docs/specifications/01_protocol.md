# ACMP Protocol Specification

## Status

Initial protocol definition for version `0.1.0`. Normative serialized schemas
and conformance tests do not yet exist.

## Protocol Mission

ACMP defines a traceable process for transforming knowledge-bearing source
material into human-reviewed, structured migration outputs.

ACMP migrates knowledge, not conversations.

## Core Principles

### Preservation Principle

Original source material must be preserved before transformation. Derived
records supplement the source; they do not silently replace it.

### Knowledge over Conversation Principle

A transcript is source evidence, not the final migration object. ACMP
extracts discrete knowledge that can be classified, reviewed, traced, and
packaged independently of the original interface sequence.

### Human Authority Principle

Humans decide whether information is approved for migration. Automated
classification, confidence, and evidence retrieval assist review but do not
create authority.

### Traceability Principle

Every derived output must retain sufficient lineage to identify its source,
transformation, verification, selection, and package context.

## Inputs

Protocol inputs may include:

- exported AI conversations;
- individual messages and attachments;
- documents, notes, and structured records;
- metadata supplied by a source platform;
- human-provided context or corrections;
- evidence used during verification;
- migration selection and packaging instructions.

An input adapter must identify its source and must not claim fidelity that it
cannot establish.

## Outputs

Protocol outputs may include:

- preserved Source Artifacts;
- Knowledge Candidates;
- Verification Records;
- verified Knowledge Objects;
- Reference Records and lineage;
- Migration Packages;
- RAG Knowledge Packages;
- manifests and processing audit records.

The final structure of these outputs is deferred to later specifications and
schemas.

## Protocol Boundaries

The protocol covers preservation, extraction, verification, transformation,
lineage, and package generation. It does not define:

- source-platform behavior;
- downstream knowledge governance;
- target application behavior or retrieval ranking;
- universal truth independent of evidence and human review;
- KGI concepts or ownership before a dedicated comparison;
- a required AI provider, database, framework, or deployment platform.

## Protocol Goals

1. Preserve source material with integrity evidence.
2. Extract reusable knowledge without losing context.
3. Make uncertainty and conflict explicit.
4. Record human verification and authority.
5. Maintain end-to-end lineage.
6. Support repeatable processing across source platforms.
7. Produce inspectable migration and RAG packages.
8. Permit future schema and implementation evolution without changing the
   core principles.

## Related Specifications

- [Ingestion](02_ingestion.md)
- [Extraction](03_extraction.md)
- [Verification](04_verification.md)
- [Knowledge Model Placeholder](05_knowledge_model.md)
- [Automation Placeholder](06_automation.md)
- [Reference Placeholder](07_reference.md)
