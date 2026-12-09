# ACMP schema-foundation decision approval record

## Document control

- Project: AI Chat Migration Protocol (ACMP)
- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Date: 2026-08-10
- Status: Owner approval recorded
- Decision scope: D01-D18
- GACP repository: `blainesmith33/governed_artifact_continuity_protocol`
- Branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- Approval-record path: `handoffs/chatgpt/2026-08-10/ACMP_Schema_Foundation_Decision_Approval_Record_2026-08-10.md`

## 1. Exact approved artifact identity

- Artifact: `ACMP_Schema_Foundation_Reconciled_Decision_Proposal_2026-08-10.md`
- Repository path: `handoffs/chatgpt/2026-08-10/ACMP_Schema_Foundation_Reconciled_Decision_Proposal_2026-08-10.md`
- Containing commit: `05f840b946c2eeac1c639974ab97227c043b60f1`
- Git blob SHA-1: `110db9b88b29ace0a7de19893d7fe914c94c471d`
- SHA-256: `12ae708951d8f50181e0964efc1048eac0224626cbd2ffa3534744325d588ba6`
- Exact size: 28,905 bytes
- Exact line count: 269

The branch tip and proposal identity were reverified immediately before this record was created. The proposal on the named branch matched the proposal at its containing commit.

## 2. Approval evidence

The owner provided this explicit approval in the governing ChatGPT continuation session on 2026-08-10:

> I approve D01-D18 in `ACMP_Schema_Foundation_Reconciled_Decision_Proposal_2026-08-10.md` as ACMP's schema-foundation decisions.

No amendment, exception, or partial rejection accompanied the approval. The actor is recorded as the project owner under the established owner-facing workflow; this record does not claim independent real-world identity verification beyond that governing interaction.

## 3. Governed effect

The exact D01-D18 contents of the identified proposal are approved as ACMP's schema-foundation decisions. They are now the authoritative decision baseline for the next bounded drafting phase.

This approval authorizes the next governed phase to draft the prose shared Data Schema Specification from D01-D18 under a later governed handoff. That drafting phase must preserve the proposal's distinctions, dependency order, audit findings, and RAG-readiness intent.

This record supplies approval evidence and does not convert the proposal itself into an ACMP specification or machine schema.

## 4. Preserved exclusions

This approval does not authorize:

- modification of the ACMP repository;
- creation or population of machine schemas or `docs/schemas/`;
- runtime implementation, APIs, persistence, adapters, or provider-specific behavior;
- a RAG package profile, embedding model, vector database, or chunking strategy;
- a requirement that Migration and RAG packages be produced as a pair;
- an external retention schedule or ACMP deletion authority;
- an ACMP/KGI mapping or reopening ADR-0008;
- modification of GACP `main`;
- any branch merge.

Those actions remain subject to their own governed authorization gates.

## 5. RAG-readiness consequence

The approved decisions establish the semantic foundation needed for later RAG-ready Consumer Packages: portable identity, exact source/version citations, provenance, scoped verification and human decisions, conflict and limitation disclosures, immutable Knowledge Objects, typed lineage, layered validation, and reproducible exact-version package manifests.

They do not yet define RAG-specific chunking, embeddings, retrieval metadata, consumer constraints, or materialization rules. Those belong to a later RAG package-profile decision and implementation phase.

## 6. Next governed action

Prepare a Git-first handoff for drafting the prose shared Data Schema Specification from the approved D01-D18 baseline. Before any ACMP repository change, publish the draft or drafting result to the authorized isolated GACP branch, review it against this approval record and the readiness assessment, and obtain the next applicable authorization.

