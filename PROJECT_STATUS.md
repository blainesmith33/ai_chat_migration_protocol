# PROJECT_STATUS — ai_chat_migration_protocol

Reviewed: 2026-12-09. Version: 0.1.0.

## Integrated baseline and recovered work

The repository retains the accepted conceptual architecture, eight original ADRs, subsystem specifications and extracted chats. The recovery adds the exact owner-approved shared prose Data Schema Specification, D01–D18 decision and approval evidence, specification approval record, readiness assessment, accepted minimum ingestion plan, handoffs and receipts. ADR-0009 records repository adoption.

The approved specification was matched to original Git blob 7bafba087dc890a264b3c18bed01cfe008cf3c97. Its recorded SHA-256 is 3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279. See [historical inventory](docs/history/README.md).

## Selected direction and remaining gates

- U1: Python, uv lock and pinned JSON Schema Draft 2020-12 validator.
- U2: offline tag URI schema identifiers.
- U3: real pilot input scope unresolved.
- U4: private output and retention boundary unresolved.
- Next: approve dependency-ordered Source Artifact contracts, machine schemas and synthetic fixtures before implementing the minimum Git ingestion slice.
- No runtime, executable schemas, conformance suite or real ingestion pilot is established. No RAG profile or KGI integration is approved.

## Recovery limitations

The original external KGI audit, review and corrections remain unrecovered; ADR-0008 preserves their accepted boundary. The governance charter was proposed, not confirmed as a standalone original. The historical integration report, patch and receipt were not found at their designated GACP paths. Local uncommitted work was not inspected. Owner-reported local validation of recovery commit e174498 matched all 23 managed documents, with zero writes on both generation passes, clean working tree and exact specification SHA-256, size and line count. Independent SHA-256 verification of other historical files remains pending. Final adoption wording is a subsequent change; rerun generator check after integration. No runtime tests were run.
