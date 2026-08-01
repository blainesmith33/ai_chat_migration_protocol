# ACMP System Architecture

## Status

Initial architecture definition for ACMP version `0.1.0`. This document
defines system responsibilities and conceptual boundaries, not an
implementation or database schema.

## System Purpose

ACMP is a knowledge migration and transformation system. It converts AI
conversations and other knowledge-bearing sources into preserved,
traceable, human-reviewed knowledge packages suitable for migration or RAG
consumption.

## Mission

ACMP migrates knowledge, not conversations.

The system must preserve original material, identify meaningful knowledge,
retain lineage, support verification, and package approved outputs without
making an AI provider or downstream knowledge platform part of the protocol
core.

## Major Subsystems

| Subsystem | Responsibility | Primary conceptual output |
| --- | --- | --- |
| Ingestion | Accept source material through adapters, preserve it, capture metadata, and establish integrity. | Source Artifact |
| Extraction | Identify discrete, classifiable statements or structures that may contain reusable knowledge. | Knowledge Candidate |
| Verification | Associate evidence and human decisions with candidates, including conflicts and rejection. | Verification Record |
| Knowledge | Represent verified knowledge for migration while retaining source and verification lineage. | Knowledge Object |
| Reference | Connect artifacts, candidates, evidence, knowledge, and packages through durable references. | Reference Record |
| Automation | Coordinate repeatable protocol steps while respecting human approval boundaries. | Workflow execution record |
| Packaging | Assemble selected knowledge, lineage, references, and manifests for a defined consumer. | Migration Package or RAG Knowledge Package |

These names describe protocol concepts. Their final fields and serialized
schemas are deliberately deferred.

## Conceptual Processing Flow

```text
Source systems
    │
    ▼
Ingestion ──► preserved Source Artifacts
    │
    ▼
Extraction ──► Knowledge Candidates
    │
    ▼
Verification ──► evidence and human decisions
    │
    ▼
Knowledge ──► verified Knowledge Objects
    │
    ├────────► Reference and lineage records
    ▼
Packaging ──► Migration or RAG Knowledge Packages
```

Automation may coordinate this flow, but it does not bypass verification or
human authority.

## Subsystem Relationships

### Ingestion and Extraction

Ingestion establishes the preserved evidence boundary. Extraction consumes
preserved artifacts and produces candidates without altering the source.
Re-extraction must remain possible when extraction rules or models change.

### Extraction and Verification

Extraction proposes; verification evaluates. Confidence scores are review
signals, not approval. Verification must be able to reject, defer, or record
conflict without removing the original candidate or source lineage.

### Verification and Knowledge

The Knowledge subsystem consumes verification outcomes. A Knowledge Object
must be traceable to the relevant candidate, evidence, and human authority.
The final Knowledge Model is not established until the planned KGI
comparison is complete.

### Reference and All Other Subsystems

Reference capability is cross-cutting. It preserves identity and lineage
across transformations without becoming a second knowledge store.

### Automation and Human Authority

Automation sequences work, records execution, and enforces configured gates.
It does not make unapproved knowledge authoritative.

### Packaging and Consumers

Packaging creates consumer-specific outputs from approved selections. A
package includes sufficient manifest and lineage information for the target
to inspect what it received. ACMP does not own the target system's runtime
governance after handoff.

## Architectural Boundaries

ACMP owns:

- source acquisition through defined adapters;
- preservation and integrity evidence;
- extraction into reviewable candidates;
- verification workflow and recorded authority;
- transformation into migration-ready knowledge;
- lineage and reference continuity;
- generation of migration and RAG packages.

ACMP does not own:

- the source platform or its native data lifecycle;
- truth merely because an AI system asserted it;
- final governance inside a downstream knowledge system;
- target-system retrieval, ranking, or application behavior;
- KGI architecture or responsibilities before the planned comparison;
- business policy unrelated to migration protocol behavior.

## Architectural Invariants

1. Preserved source material is never silently replaced by a transformation.
2. Every derived result retains lineage to its inputs and processing context.
3. Human approval is explicit and distinguishable from automated scoring.
4. Conflicts remain visible until resolved or deliberately accepted.
5. Packages are reproducible from identified source, rules, decisions, and
   versions where practical.
6. Provider-specific behavior remains behind adapters.
7. Deferred models and schemas are not implied by conceptual names.

## Related Specifications

- [Protocol](../specifications/01_protocol.md)
- [Ingestion](../specifications/02_ingestion.md)
- [Extraction](../specifications/03_extraction.md)
- [Verification](../specifications/04_verification.md)
- [Knowledge Model Placeholder](../specifications/05_knowledge_model.md)
- [Automation Placeholder](../specifications/06_automation.md)
- [Reference Placeholder](../specifications/07_reference.md)
