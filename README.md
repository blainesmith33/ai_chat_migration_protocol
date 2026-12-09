# AI Chat Migration Protocol (ACMP)

Version: `0.1.0` — documentation-first, pre-implementation.

## Mission

ACMP migrates knowledge, not conversations. It is a platform-independent knowledge preservation, migration and transformation protocol intended to make accumulated intellectual work portable across AI environments without losing evidence, authority, uncertainty or history.

A conversation export preserves messages. ACMP aims to preserve decisions, requirements, procedures and other knowledge as inspectable records linked to immutable retained source content. It accepts any externally authorized knowledge-bearing source that an approved adapter can represent.

## Why ACMP exists

Years of AI-assisted research, software development and business planning can leave valuable intellectual work scattered across conversations, documents, repositories and generated artifacts. Exporting or summarizing those sources does not establish which decisions remain current, what evidence supports them, or which proposals were actually approved.

ACMP is intended to preserve intellectual continuity: the ability to inspect, correct, migrate and reuse accumulated knowledge independently of the platform on which it originated. Its local-first direction supports private knowledge collections and future retrieval-augmented generation (RAG) without requiring a particular AI provider, database or retrieval engine.

Intended use cases include:

- Migrating knowledge between AI accounts and providers.
- Reconstructing project context, requirements, decisions and implementation history.
- Preparing inspectable knowledge collections for local-first business AI and RAG.
- Preserving historical evidence, conflicting interpretations and approval context.
- Supporting future ongoing knowledge maintenance under human governance.

These are intended applications, not claims of implemented functionality. See the [Project Description](docs/ACMP_Project_Description.md) for broader motivation.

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

The conceptual processing path is authorized source → Ingestion → Extraction → Verification → Knowledge → independently requested Packaging. Reference and Automation span the processing capabilities; this is a logical responsibility model, not a required deployment topology. There is no separate persistent Verified Knowledge record.

## Shared data contract

The owner approved D01–D18 and the shared prose Data Schema Specification on 2026-08-10. The original specification is preserved byte-for-byte at [docs/specifications/data_schema.md](docs/specifications/data_schema.md); its historical draft header is interpreted by [ADR-0009](docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md). Repository adoption is recorded in ADR-0009 following the December 2026 recovery and owner-directed integration.

The contract defines UTF-8 JSON interchange, JSON Schema Draft 2020-12, canonical object kinds, shared envelopes and payloads, logical and exact-version identity, authority, structured absence, citation resolution, lifecycle, provenance, detached integrity bindings, compatibility, diagnostics and conformance evidence. It does not establish executable schemas or runtime functionality.

Key shared design choices include:

- Seven canonical serialized record kinds, with a Protocol-owned envelope and subsystem-owned payload.
- UUIDv7 identifiers, separating stable logical identity from immutable exact-version identity.
- Structured absence distinguishing unavailable, unknown, inapplicable and redacted information.
- Exact-version citations, detached byte-integrity bindings and traceable lifecycle events.
- Six independently reported validation layers: representation integrity, structural schema, profile/extension, object semantics, referential lineage and subsystem constraints.

Passing a structural validator does not establish truth, human approval, migration eligibility or downstream acceptance.

## Authority and boundaries

- Source authorization comes from humans or external governance; ACMP records rather than grants it.
- Retained source content is immutable except externally authorized policy deletion. Corrections and replacements preserve linked history.
- Known provenance is recorded; missing evidence and uncertainty remain visible.
- Confidence, schema validity, integrity and workflow success do not confer human approval or truth.
- Packaging owns package semantics; Automation coordinates without bypassing gates.
- Migration and RAG packages are independently requested. RAG-specific chunking, embeddings, indexing and retrieval are not established.
- ACMP ends at inspectable consumer handoff. KGI independently governs representations it accepts. GACP governs development handoffs, not ACMP runtime. Named integrations require separate approved contracts.

## Consumer outputs

A Migration Package is intended to support knowledge continuity in another environment. A RAG Package is intended to supply selected knowledge and evidence to an approved retrieval consumer. Each has its own selection, manifest, eligibility and limitations; neither requires the other. Future RAG profiles must separately define chunking, embeddings, indexing, retrieval metadata and deletion behavior.

## Implementation direction

The accepted minimum ingestion plan targets a read-only Git commit-tree adapter, Source Artifact records, detached integrity and validation reports, private storage, idempotency and synthetic conformance fixtures. Python, uv, a pinned Draft 2020-12 validator and offline tag URI identifiers were selected for future implementation. The exact real-pilot input scope and private output/retention boundary remain unresolved. No actual Kimbers Kreations ingestion is authorized by this document.

The next bounded development sequence is to:

1. Define the Source Artifact/Ingestion payload contract and Git repository source adapter contract.
2. Finalize the offline schema identifier and catalog convention.
3. Develop and review the minimum shared machine schemas and synthetic conformance fixtures.
4. Implement and validate the read-only Git ingestion runner and private store.
5. Separately authorize the real pilot inputs, destination and retention rules before ingestion.

The historical Kimbers Kreations plan recommends three pinned Markdown files, not repository-wide ingestion. The first milestone stops at validated Source Artifacts, before Extraction or RAG.

## Repository guide

- [Project Description](docs/ACMP_Project_Description.md)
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

Conceptual architecture and all nine accepted ADRs are integrated. Approved schema decisions and prose, historical evidence and implementation planning have been recovered and adopted. Machine schemas, subsystem-specific contracts, conformance fixtures and runtime implementation remain gated. Version 0.1.0 is unchanged.

Run `python3 scripts/bootstrap_acmp_docs.py --check` to verify managed documentation. The owner-reported recovery and final adoption validation matched all 23 managed documents with zero drift and zero writes. Recheck after subsequent documentation changes.
