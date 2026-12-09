# ACMP shared Data Schema prose-integration review handoff

## Document control

- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Subject project: AI Chat Migration Protocol (ACMP)
- Handoff ID: `acmp-shared-data-schema-prose-integration-review-2026-08-10`
- Date: 2026-08-10
- Status: Proposed; exact publication and execution authorization pending
- Artifact class: Governed integration instruction; uncommitted review phase only
- GACP repository: `blainesmith33/governed_artifact_continuity_protocol`
- GACP branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- Expected GACP starting tip: `cbcd000d09c0ababe984af7cc2ba7c89bbef433d` or a verified fast-forward descendant containing only already-authorized artifacts
- ACMP repository: `blainesmith33/ai_chat_migration_protocol`
- Expected authoritative ACMP baseline: `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`
- Proposed ACMP review branch: `acmp/shared-data-schema-prose-integration-review-20260810`
- Coordinating agent: ChatGPT
- Execution agent: local Codex on the owner's XPS

## 1. Owner Decision Summary

Codex is being asked to perform only the first internal gate recommended by the accepted planning result: integrate the already-approved exact shared Data Schema prose baseline into ACMP's generator-managed documentation structure, validate the complete nine-path result, and stop with the ACMP changes uncommitted for owner review.

Codex may:

- verify and fetch GACP and ACMP remote state without merging or rebasing;
- create the named isolated ACMP review branch from the exact current `origin/main` baseline;
- retrieve and verify the exact approved 665-line Data Schema Specification from GACP;
- modify only the nine ACMP paths listed in section 5, updating the generator source first;
- run the required generator, integrity, structure, link, idempotence, protected-path, and Git checks;
- leave the validated ACMP changes uncommitted on the isolated local review branch;
- publish only the three review artifacts named in section 8 to the specified isolated GACP branch.

Codex may not:

- stage, commit, push, merge, or publish any ACMP change;
- modify ACMP `main` or any remote ACMP ref;
- create machine-readable schemas, runtime code, fixtures, configuration, an ingestion runner, or a RAG profile;
- inspect or modify Kimbers Kreations during this phase;
- perform any ingestion;
- modify GACP outside the three result paths authorized in section 8;
- alter the exact approved Data Schema Specification bytes;
- edit or adopt the unmanaged misspelled ACMP architecture draft;
- publish secrets, credentials, private data, local absolute paths, or unrelated repository content.

If successful, the owner will receive the actual uncommitted ACMP patch, a readable interpretation report, and validation evidence. A later owner approval will still be required before Codex may commit or push the ACMP documentation integration. Machine-schema and ingestion implementation remain a separate later gate.

## 2. Settled owner decisions and authorization boundary

The owner has settled the two implementation choices identified as U1 and U2 in the accepted Codex plan:

- U1: **Python package, `uv` lock, and pinned JSON Schema Draft 2020-12 validator.**
- U2: **An owner-approved offline `tag:` URI namespace for permanent schema identifiers.**

These decisions remove later implementation ambiguity and must be carried forward. They do not authorize Python packaging, dependencies, schema publication, namespace-convention invention, runtime code, fixtures, or ingestion during this handoff.

This handoff becomes authorized only if the owner receives its exact publication facts and states the exact authorization response presented by the coordinating agent. Publication of this unchanged handoff to the specified public GACP branch then authorizes:

1. this bounded uncommitted ACMP documentation-integration review phase;
2. the local ACMP branch creation and nine-path working-tree changes described here;
3. the validations described here; and
4. publication of exactly the three GACP review artifacts named in section 8.

It does not authorize ACMP staging, commit, push, merge, machine schemas, code, Kimbers Kreations access, ingestion, private-store creation, RAG work, or modification of any `main` branch.

## 3. Mandatory bootstrap and authority chain

Codex must use Git evidence rather than conversation memory. Before modifying ACMP, it must:

1. Verify GACP and ACMP local repository identities, remotes, current branches, upstreams, worktrees, indexes, and freshly fetched remote refs.
2. Read the GACP `AGENTS.md` completely.
3. Read `GACP_File_First_Governed_Handoff_Workflow.md` completely.
4. Read this handoff completely from its containing commit.
5. Read these GACP artifacts completely:
   - `handoffs/chatgpt/2026-08-10/ACMP_Schema_Foundation_Reconciled_Decision_Proposal_2026-08-10.md`
   - `handoffs/chatgpt/2026-08-10/ACMP_Schema_Foundation_Decision_Approval_Record_2026-08-10.md`
   - `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Draft_2026-08-10.md`
   - `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Approval_Record_2026-08-10.md`
   - `handoffs/codex/2026-08-10/ACMP_Integration_and_Kimbers_Kreations_Minimum_Ingestion_Plan_2026-08-10.md`
   - `handoffs/codex/2026-08-10/ACMP_Integration_and_Kimbers_Kreations_Minimum_Ingestion_Result_2026-08-10.json`
6. Read all applicable ACMP instructions, the generator, its complete managed-document set, and current repository status at the verified baseline.
7. Verify that the approved Data Schema Specification is exactly 40,439 bytes and 665 lines, has SHA-256 `3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279`, is UTF-8 without BOM, uses LF endings, and ends with LF.

The approved prose specification and its approval record are the substantive authority. The accepted Codex plan at result commit `cbcd000d09c0ababe984af7cc2ba7c89bbef433d` defines the reviewed repository-integration scope. ACMP retains authority over its generator and repository structure.

## 4. Repository-state and branch rules

### 4.1 GACP

- Use only `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`.
- The starting tip must contain this handoff and the authority chain above.
- A verified fast-forward descendant is acceptable only when it contains already-authorized artifacts and does not change this task's authority.
- Do not modify GACP `main`.
- Preserve unrelated work and stop if the three result paths cannot be created without overlap.

### 4.2 ACMP

- Fetch without merging or rebasing.
- Require fresh `origin/main` to equal `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`; stop if it differs.
- Require a clean tracked worktree and index at the baseline. Preserve the ten pre-existing untracked paths under `movie_library_inventory/` without reading, hashing content, editing, staging, cleaning, or publishing them.
- Create `acmp/shared-data-schema-prose-integration-review-20260810` from the exact verified `origin/main` commit. If that local or remote branch already exists, stop unless its state is proven to be the exact authorized continuation of this operation.
- Keep every ACMP change uncommitted and unstaged at completion.
- Do not push the ACMP branch.
- Preserve `docs/architecture/decisions/ACMP_System_Archetecture.md` byte-for-byte, outside generator control and outside the diff.

## 5. Exact authorized ACMP change scope

Codex may change only these paths:

| Path | Authorized effect |
| --- | --- |
| `scripts/bootstrap_acmp_docs.py` | Modify the manifest, embedded document archive, and generated index/status sources. This must be edited first because it remains the source of truth. |
| `docs/specifications/data_schema.md` | Add as a generated file reproducing the exact approved 40,439 bytes. |
| `docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md` | Add a generated repository-local adoption ADR with the exact authority, preserved-draft-header interpretation, and explicit future gates. |
| `README.md` | Link the approved prose baseline and preserve the separate machine-schema and implementation status. |
| `docs/README.md` | Index the specification and ADR and correct only the now-stale shared-prose status. |
| `docs/architecture/ACMP_System_Architecture.md` | Add the approved shared specification to related authoritative documents without claiming implementation. |
| `docs/architecture/ACMP_Technical_Architecture.md` | Correct the shared-prose status while preserving all machine-schema, subsystem-contract, fixture, and runtime gates. |
| `docs/specifications/01_protocol.md` | Link the approved contract and distinguish canonical prose vocabulary from absent executable schemas and conformance fixtures. |
| `docs/specifications/08_roadmap.md` | Mark the shared prose specification complete while retaining all later gated work. |

No other ACMP path may change. `VERSION`, `docs/schemas/`, all runtime/package paths, all other managed documents, local-only content, and the unmanaged misspelled draft are excluded.

The exact prose artifact must not be rewritten to remove its draft-era title or document-control wording. ADR-0009 and the affected ACMP-owned status/index text must explain that the preserved bytes are authoritative through their separate GACP approval record and this later repository-local integration review.

No wording may imply that:

- machine schemas, subsystem contracts, conformance fixtures, or runtime implementation exist;
- validation proves truth, authorization, approval, package fitness, or downstream acceptance;
- a Source Artifact payload schema, Git adapter, Kimbers Kreations authorization, Consumer Package, or RAG profile exists;
- U1 or U2 has already been implemented.

## 6. Required integration mechanics

Codex must:

1. Retrieve the exact approved specification from its authoritative GACP commit and verify it before use.
2. Decode the current generator archive without treating generated Markdown as an independent source of truth.
3. Draft ADR-0009 and the minimum status/index changes authorized above.
4. Update the generator's `MANIFEST`, embedded document archive, and `_DOCS_INDEX` deterministically.
5. Generate every managed output from the updated generator.
6. Run a second generation proving zero additional writes.
7. Run generator check mode.
8. Inspect the complete actual diff and prove that only the nine authorized paths changed.
9. Leave the ACMP changes uncommitted and unstaged for owner review.

At minimum, run the repository commands specified by the accepted plan:

```text
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py --list
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py --check
git diff --check
```

Codex may use a reviewable one-off mechanical procedure to update the embedded generator archive. It must not add that helper to ACMP unless a new owner authorization explicitly allows it.

## 7. Required validation and review evidence

Codex must verify and report:

- exact specification SHA-256, byte count, line count, UTF-8/no-BOM, LF endings, and final newline;
- generator manifest count and complete listing after integration;
- first generation result, second-pass idempotence, and check-mode result;
- Python syntax/AST validity for the generator without writing bytecode;
- link resolution for all managed Markdown links;
- one H1 per managed Markdown document, balanced fenced blocks, no tabs, no trailing whitespace, and final newlines;
- `git diff --check`;
- exact changed-path equality with section 5;
- unchanged hashes for the unmanaged misspelled draft and every pre-existing tracked path outside the authorized set;
- preservation of the pre-existing local-only paths without publishing their content or local absolute paths;
- no staged ACMP changes, no ACMP commit, no ACMP push, and no remote ACMP branch creation;
- no Kimbers Kreations access or change;
- no machine schema, code, fixture, configuration, ingestion, private output, or RAG artifact.

The review package must be generated from the actual uncommitted ACMP state. It must distinguish:

- the exact approved artifact adopted byte-for-byte;
- repository-local interpretive wording that requires owner review;
- mechanical generator/archive changes;
- unchanged exclusions and future gates.

## 8. Required durable GACP outputs

Codex may create and publish exactly these three new files on the authorized GACP branch:

1. `handoffs/codex/2026-08-10/ACMP_Shared_Data_Schema_Prose_Integration_Review_2026-08-10.md`
2. `handoffs/codex/2026-08-10/ACMP_Shared_Data_Schema_Prose_Integration_Diff_2026-08-10.patch`
3. `handoffs/codex/2026-08-10/ACMP_Shared_Data_Schema_Prose_Integration_Result_2026-08-10.json`

The Markdown review must contain:

- an owner-facing summary of the actual proposed ACMP change;
- verified repository and authority state;
- the complete human-readable effect for all generated Markdown changes;
- the full ADR-0009 text and all changed ACMP-owned status/index wording in reviewable form;
- exact-identity evidence for `docs/specifications/data_schema.md` without asking the owner to reapprove its already-approved substance;
- an explanation of the generator/archive mechanical change;
- validation results, limitations, risks, and stop conditions;
- exact ACMP working branch and uncommitted-state evidence;
- a clear next gate for owner approval or rejection of the actual ACMP integration diff.

The patch must be the complete reproducible Git patch from the actual ACMP working tree relative to baseline `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`. It may contain the already-public approved prose artifact and public ACMP documentation, but it must not contain local paths, private data, unrelated files, or content from the excluded local-only paths.

The JSON receipt must identify:

- protocol and receipt version;
- handoff ID, handoff path, and containing commit;
- status: `PASS`, `BLOCKED`, or `INDETERMINATE`;
- verified GACP and ACMP repository identities, branches, remotes, and commits;
- the selected U1 and U2 decisions as recorded future implementation inputs;
- ACMP branch and exact uncommitted changed paths;
- exact GACP result paths, hashes, byte counts, and line counts;
- checks and results;
- exceptions and limitations;
- confirmation that ACMP was not staged, committed, pushed, or merged;
- confirmation that Kimbers Kreations was not accessed or changed;
- confirmation that no implementation or ingestion occurred;
- the next owner gate.

If blocked, Codex must publish the narrowest safe review and receipt permitted here. It may omit the patch only when no authorized ACMP diff was safely produced; the receipt must explicitly state that omission and why.

## 9. GACP publication authorization and mechanics

Once this exact handoff is owner-authorized and published, publication of the three result files in section 8 to the named isolated GACP branch is authorized within the same bounded phase. Routine validation, exact staging, scoped commit, and normal fast-forward push of only those files do not require another owner approval.

Before result publication, Codex must:

1. Re-fetch GACP.
2. Verify a normal fast-forward from the authorized branch state containing this handoff.
3. Verify that all result paths are new and no other GACP path is staged.
4. Validate UTF-8 and final newlines for text artifacts, JSON parseability, hashes, sizes, and line counts.
5. Inspect the staged file list and staged diff.
6. Commit with a narrow subject describing the uncommitted ACMP integration review result.
7. Push normally; never force-push.
8. Verify the remote branch tip, exact changed-file list, local/upstream equality, and allowed final GACP state.

The public result must not expose private or local-only content. It may expose only the already-public approved specification, public ACMP documentation changes, minimized repository evidence, and validation results required for review.

## 10. Mandatory stop conditions

Stop before or during ACMP modification, and publish a bounded `BLOCKED` or `INDETERMINATE` result when safe, if:

- any required GACP artifact, approval, hash, or containing commit cannot be verified;
- GACP or ACMP repository identity or remote cannot be verified;
- fresh ACMP `origin/main` differs from the expected baseline;
- the ACMP tracked worktree or index is not clean at preflight;
- the named ACMP review branch already exists without exact continuation evidence;
- applicable repository instructions conflict with this handoff;
- the exact specification bytes cannot be reproduced;
- an unexpected ACMP path must change;
- generator output is non-idempotent or validation fails;
- the resulting wording requires a material architecture decision not already approved;
- local-only, sensitive, private, or unrelated content would enter a public result;
- a required action would stage, commit, push, merge, ingest, access Kimbers Kreations, or cross into machine-schema/runtime scope;
- GACP result publication would not be a normal fast-forward;
- any action requires authority excluded here.

A governed stop is a valid result and must not be bypassed.

## 11. Completion and return

After publishing and verifying the GACP result, Codex should return only a compact conversational receipt containing:

- status;
- GACP branch;
- result commit;
- the three result paths, or the safely produced subset if blocked;
- ACMP local review branch and whether its nine-path changes remain uncommitted and unstaged;
- confirmation that ACMP was not pushed or merged;
- confirmation that Kimbers Kreations was not accessed or changed;
- next owner gate.

ChatGPT will retrieve the result from Git, independently review the actual diff and evidence, summarize it for the owner, and present the exact next governed handshake. The owner will not be asked to relay the substantive result manually.
