# AI Chat Migration Protocol (ACMP)

Version: `0.1.0` — documentation-first, pre-implementation.

## Mission

ACMP migrates knowledge, not conversations. It is a platform-independent knowledge preservation, migration and transformation protocol intended to make accumulated intellectual work portable across AI environments without losing evidence, authority, uncertainty or history.

A conversation export preserves messages. ACMP aims to preserve decisions, requirements, procedures and other knowledge as inspectable records linked to immutable retained source content. It accepts any externally authorized knowledge-bearing source that an approved adapter can represent.

## Architecture

Protocol defines shared contracts; Roadmap defines sequencing. Neither is a runtime component.

| Capability | Responsibility | Canonical record |
| --- | --- | --- |
| Ingestion | Acquire and preserve authorized sources | Source Artifact |
| Extraction | Identify reviewable knowledge and exclusions | Knowledge Candidate |
| Verification | Record evaluation, evidence and scoped human decisions | Verification Record |
| Knowledge | Create or update eligible portable knowledge | Knowledge Object |
| Reference | Durable identity, citations, lineage and history | Reference Record |
| Automation | Coordinate workflows, gates and retries | Workflow Execution Record |
| Packaging | Independently requested consumer outputs and manifests | Consumer Package |

Reference and Automation span the processing capabilities. There is no separate persistent Verified Knowledge record.

## Shared data contract

The owner approved D01–D18 and the shared prose Data Schema Specification on 2026-08-10. The original specification is preserved byte-for-byte at [docs/specifications/data_schema.md](docs/specifications/data_schema.md); its historical draft header is interpreted by [ADR-0009](docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md). Repository adoption is recorded in ADR-0009 following the December 2026 recovery and owner-directed integration.

The contract defines UTF-8 JSON interchange, JSON Schema Draft 2020-12, canonical object kinds, shared envelopes and payloads, logical and exact-version identity, authority, structured absence, citation resolution, lifecycle, provenance, detached integrity bindings, compatibility, diagnostics and conformance evidence. It does not establish executable schemas or runtime functionality.

## Authority and boundaries

- Source authorization comes from humans or external governance; ACMP records rather than grants it.
- Retained source content is immutable except externally authorized policy deletion. Corrections and replacements preserve linked history.
- Known provenance is recorded; missing evidence and uncertainty remain visible.
- Confidence, schema validity, integrity and workflow success do not confer human approval or truth.
- Packaging owns package semantics; Automation coordinates without bypassing gates.
- Migration and RAG packages are independently requested. RAG-specific chunking, embeddings, indexing and retrieval are not established.
- ACMP ends at inspectable consumer handoff. KGI independently governs representations it accepts. GACP governs development handoffs, not ACMP runtime. Named integrations require separate approved contracts.

## Implementation direction

The accepted minimum ingestion plan targets a read-only Git commit-tree adapter, Source Artifact records, detached integrity and validation reports, private storage, idempotency and synthetic conformance fixtures. Python, uv, a pinned Draft 2020-12 validator and offline tag URI identifiers were selected for future implementation. The exact real-pilot input scope and private output/retention boundary remain unresolved. No actual Kimbers Kreations ingestion is authorized by this document.

## Repository guide

- [Documentation index](docs/README.md)
- [System architecture](docs/architecture/ACMP_System_Architecture.md)
- [Technical architecture](docs/architecture/ACMP_Technical_Architecture.md)
- [Protocol](docs/specifications/01_protocol.md)
- [Shared data contract](docs/specifications/data_schema.md)
- [Roadmap](docs/specifications/08_roadmap.md)
- [Historical decisions, approvals and plans](docs/history/README.md)
- [Project status](PROJECT_STATUS.md)
- `extracted_chats/`: preserved historical conversations and raw archives.
- `scripts/bootstrap_acmp_docs.py`: deterministic managed-document generator.
- `docs/schemas/`, runtime source and tests: future work, not established.

## Current status

Conceptual architecture and eight original ADRs are integrated. Approved schema decisions and prose, historical evidence and implementation planning have been recovered and adopted. Machine schemas, subsystem-specific contracts, conformance fixtures and runtime implementation remain gated. Version 0.1.0 is unchanged.

Run `python3 scripts/bootstrap_acmp_docs.py --check` to verify managed documentation. The owner-reported recovery validation matched all 23 managed documents with zero drift and zero writes on both generation passes.
