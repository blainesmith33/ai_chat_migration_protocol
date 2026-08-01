# AI Chat Migration Protocol (ACMP)

The AI Chat Migration Protocol is a governed, platform-independent system for preserving, interpreting, organizing, verifying, and transferring knowledge created through AI-assisted work.

ACMP addresses a problem that ordinary chat-export and migration tools do not: valuable work is rarely contained in a single clean document or conversation. It is distributed across years of chats, project instructions, uploaded files, generated documents, decisions, corrections, evolving ideas, and relationships between conversations. A simple export may preserve the raw data, but it does not preserve the usable knowledge structure, explain how conclusions were reached, distinguish authoritative decisions from abandoned ideas, or make that knowledge readily usable in another AI environment.

ACMP is being designed to convert approved knowledge-bearing sources into structured, traceable, reusable knowledge without destroying or silently rewriting the original record. It can support migration between AI accounts or platforms, but migration is only one of its outputs. The same processed knowledge can also be packaged into retrieval-augmented generation (RAG) sources, organizational knowledge bases, archival packages, audit records, or other consumer-specific formats.

The system begins by preserving source artifacts as immutable records while they remain under retention. Corrections and updates create new versions rather than altering history. Authorized deletion can occur under an applicable retention policy, but the deletion itself must leave an auditable record. ACMP does not promise impossible “perfect provenance”; instead, it requires sufficient and transparent lineage, with any gaps, uncertainty, or limitations kept visible.

ACMP then identifies and extracts meaningful content from the preserved sources. This may include decisions, requirements, policies, definitions, project history, unresolved questions, rejected approaches, responsibilities, evidence, references, and other knowledge-bearing elements. Its extraction model is extensible so that new source types and knowledge categories can be added over time. Irrelevant or repetitive material may be excluded from derived outputs, but it is not deleted from the preserved source merely because the system classifies it as noise.

Extracted material is evaluated and organized into structured Knowledge Objects. Verification records capture what was checked, how it was checked, what evidence was used, and the resulting confidence or status. Verification supports the knowledge model rather than creating a separate, falsely absolute category of “verified knowledge.” Conflicts, uncertainty, superseded conclusions, and incomplete evidence remain visible instead of being flattened into a misleading single answer.

References and citations are preserved as resolvable links wherever possible. ACMP maintains historical relationships between sources, extracted information, decisions, verification activity, and final knowledge objects. Each originating subsystem retains its own provenance metadata, while the Reference subsystem manages citations and historical lineage links that must remain usable across the larger system.

The resulting knowledge can be packaged according to the needs of a particular consumer. One source collection may produce several packages—for example, an AI-account migration package, a RAG-ready knowledge collection, a human-readable archive, or an audit package. Migration and RAG outputs are independent capabilities; ACMP does not require them to be generated together. Packaging remains separate from automation so that orchestration cannot silently redefine the contents or rules of an output.

ACMP is organized into governed subsystems:

- **Protocol** defines the shared objects, metadata, lifecycle, versioning, compatibility rules, and cross-system requirements.
- **Ingestion** accepts approved knowledge-bearing sources and records their identity, integrity, provenance, and ingestion history.
- **Extraction** identifies meaningful information while preserving its connection to the source.
- **Verification** evaluates claims, conflicts, evidence, and uncertainty without erasing ambiguity.
- **Knowledge Model** structures extracted information into durable and reusable Knowledge Objects.
- **Reference** maintains citations, resolvable source relationships, and historical lineage.
- **Automation** coordinates repeatable workflows without taking ownership of the rules or outputs belonging to other subsystems.
- **Packaging** produces consumer-specific migration, RAG, archival, and audit deliverables.
- **Governance** establishes authority, approval, accountability, retention, correction, deletion, and change-control requirements.
- **Roadmap** records planned development but is not itself a runtime subsystem.

ACMP is not limited to ChatGPT exports or even to AI-platform data. It is intended to accept any approved knowledge-bearing source, including conversation exports, documents, repositories, project instructions, structured datasets, generated artifacts, and other records relevant to reconstructing a body of work.

The ultimate goal is to give people and organizations durable control over knowledge developed with AI. They should be able to move that knowledge between accounts and platforms, reuse it in future systems, inspect where it came from, understand how it changed, and challenge or correct the system’s interpretation. ACMP is therefore not merely a data-transfer utility. It is governed knowledge infrastructure designed to preserve continuity, transparency, auditability, and human agency across changing AI environments.
