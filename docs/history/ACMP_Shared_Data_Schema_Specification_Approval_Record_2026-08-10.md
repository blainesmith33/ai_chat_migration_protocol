# ACMP shared Data Schema Specification approval record

## Document control

- Project: AI Chat Migration Protocol (ACMP)
- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Date: 2026-08-10
- Status: Owner approval recorded; Git publication pending
- Decision scope: Shared Data Schema Specification baseline and section 24 interpretations
- GACP repository: `blainesmith33/governed_artifact_continuity_protocol`
- Branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- Approval-record path: `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Approval_Record_2026-08-10.md`

## 1. Exact approved artifact identity

- Artifact: `ACMP_Shared_Data_Schema_Specification_Draft_2026-08-10.md`
- Repository path: `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Draft_2026-08-10.md`
- Containing commit: `ecd799d97da80814fe8d940ebf59277c370219eb`
- Git blob SHA-1: `7bafba087dc890a264b3c18bed01cfe008cf3c97`
- SHA-256: `3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279`
- Exact size: 40,439 bytes
- Exact line count: 665
- Governing D01-D18 approval record commit: `e8e6e7f481676cb1aa4d76536439173cb824203a`

The branch, commit, Git blob, SHA-256, size, line count, and complete section 24 text were reverified before this record was prepared. The published artifact matched the locally preserved approved bytes exactly.

## 2. Approval evidence

The owner provided this explicit approval in the governing ChatGPT continuation session on 2026-08-10:

> I approve `ACMP_Shared_Data_Schema_Specification_Draft_2026-08-10.md` as ACMP’s shared Data Schema Specification baseline, including the six interpretations in section 24.

No amendment, exception, reservation, or partial rejection accompanied the approval. The actor is recorded as the project owner under the established owner-facing workflow; this record does not claim independent real-world identity verification beyond that governing interaction.

## 3. Governed effect

The exact content of the identified 665-line artifact is approved as ACMP's shared Data Schema Specification baseline. Its prose requirements and canonical vocabulary are now authoritative for subsequent governed ACMP specification, schema, conformance, and subsystem-contract work within the limits below.

This approval resolves the draft's `pending owner approval` condition through this separate evidence record. It does not alter the approved artifact's exact bytes or silently rewrite its document-control text.

The six section 24 interpretations are approved together with the baseline:

1. The seven `object_kind` tokens and the field and token spellings in the approved artifact are canonical.
2. Supporting-structure IDs use the UUIDv7 lexical form and cannot collide with existing ACMP IDs, while remaining supporting structures rather than additional canonical kinds.
3. Exact-full-record byte digests use a detached integrity binding; in-record digests declare narrower coverage.
4. Selector ends are exclusive by default, `byte_range` uses a zero-based start plus length, and JSON structured paths use JSON Pointer.
5. The shared edge table fixes meanings and directions; final source and target kind constraints, cardinality, cycle rules, and inverses remain for the separately reviewed Reference contract.
6. The baseline defines shared payload obligations without finalizing subsystem field sets, status vocabularies, transitions, or processing rules.

No exception to approved decisions D01-D18 is introduced.

## 4. Authorization granted for the next phase

This approval authorizes preparation of a later governed ACMP integration proposal for the approved prose baseline and dependency-ordered subsystem-contract work derived from it.

That work must preserve the approved artifact's exact semantics, contract-ownership boundaries, six interpretations, D01-D18 traceability, explicit non-claims, and RAG-readiness boundary. Any proposed ACMP change must identify its target paths, generator or index effects, validation plan, exact diff, and authorization gate before integration.

## 5. Preserved exclusions

This approval does not authorize:

- direct modification of the ACMP repository under this approval action;
- creation or population of machine schemas or `docs/schemas/`;
- runtime implementation, APIs, persistence, adapters, or provider-specific behavior;
- a RAG Consumer Package profile, embedding model, vector database, chunking strategy, or retrieval policy;
- an ACMP/KGI identity mapping, compatibility contract, acknowledgment rule, or lifecycle propagation rule;
- a receiving system's acceptance, reliance, or governance decision;
- modification of GACP `main`;
- any branch merge.

Those actions remain subject to their own governed authorization gates.

## 6. RAG-readiness consequence

The approved baseline supplies the shared semantic contract required for later RAG-ready Consumer Packages: canonical records, portable logical and exact-version identity, source-region citations, provenance, scoped Verification outcomes, immutable Knowledge Objects, structured disclosures, typed lineage, layered validation, and reproducible package manifests.

It does not define or approve RAG-specific chunking, embeddings, retrieval metadata, index deletion behavior, consumer constraints, or materialization rules. Those remain later RAG profile and implementation decisions.

## 7. Next governed action

Publish this exact approval record to the named isolated GACP branch after explicit publication authorization. Then prepare a Git-first ACMP integration proposal that identifies the approved specification's destination, documentation-generator and index effects, validation requirements, and bounded change scope without modifying ACMP until that later proposal is reviewed and authorized.