# ACMP integration and Kimbers Kreations ingestion-readiness planning handoff

## Document control

- Continuity protocol: Governed Artifact Continuity Protocol (GACP)
- Subject projects: AI Chat Migration Protocol (ACMP) and Kimbers Kreations
- Handoff ID: `acmp-kimbers-ingestion-readiness-planning-2026-08-10`
- Date: 2026-08-10
- Status: Owner-authorized for Codex execution and governed result publication
- Artifact class: Governed integration instruction; inspection and planning only
- GACP repository: `blainesmith33/governed_artifact_continuity_protocol`
- GACP branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- ACMP repository: `blainesmith33/ai_chat_migration_protocol`
- Expected authoritative ACMP baseline: `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`
- Kimbers Kreations repository: `kimbers7076/kimbers_kreations`
- Coordinating agent: ChatGPT
- Execution agent: local Codex on the owner's XPS

## 1. Owner Decision Summary

Codex is being asked to retrieve the approved ACMP schema-foundation authority from GACP, inspect the authoritative local ACMP repository, inspect Kimbers Kreations only as needed to plan a safe first pilot, and publish an exact ACMP integration proposal plus the minimum Kimbers Kreations ingestion implementation plan back to GACP.

Codex may:

- fetch remote state without merging or rebasing;
- inspect GACP, ACMP, and Kimbers Kreations repositories read-only;
- read applicable repository instructions and governed authority artifacts;
- run non-destructive checks, inventories, generator listing/check commands, and existing tests that do not modify tracked project content;
- identify exact proposed paths, generator/index effects, validation requirements, risks, ambiguities, and recommended phase boundaries;
- create and publish only the two governed result artifacts named in section 8 on the specified isolated GACP branch.

Codex may not:

- modify ACMP or Kimbers Kreations tracked or untracked project content;
- create or populate ACMP machine schemas or ingestion software;
- perform an actual ingestion;
- change GACP outside the two result paths authorized in section 8;
- commit to or modify any repository's `main` branch;
- merge, rebase, delete branches, force-push, or perform destructive cleanup;
- treat its recommendations as owner-approved implementation authority;
- publish secrets, credentials, raw private business material, personal data, or unnecessary source content.

The expected result is a decision-ready proposal explaining exactly how the approved shared Data Schema Specification should be integrated into ACMP and the smallest implementation slice required to perform a genuine governed Source Artifact ingestion of Kimbers Kreations. A later owner gate remains mandatory before any ACMP or Kimbers Kreations implementation.

## 2. Owner authorization evidence

Before publication, the owner received the plain-English summary above in the governing ChatGPT continuation session. The owner then stated:

> yes, I approve that. go ahead and then provide me with the codex prompt

This approval authorizes:

1. publication of this bounded assignment to the named isolated GACP branch;
2. Codex execution within the allowed inspection and planning scope;
3. publication of the two result artifacts named in section 8 to that same branch.

It does not authorize ACMP or Kimbers Kreations implementation, schema creation, ingestion, a RAG Consumer Package profile, modification of `main`, or any merge.

## 3. Mandatory bootstrap and authority chain

Codex must use Git evidence rather than conversation memory. Before substantive work, it must:

1. Verify each local repository identity, configured remote, current branch, worktree/index state, and relevant fetched remote refs.
2. Read the GACP repository `AGENTS.md` completely.
3. Read `GACP_File_First_Governed_Handoff_Workflow.md` completely.
4. Read this handoff completely from the commit that contains it.
5. Read the following governed GACP artifacts completely:
   - `handoffs/codex/2026-08-07/GACP_Operationalization_Assessment_2026-08-07.md`
   - `handoffs/codex/2026-08-07/ACMP_Knowledge_Model_Data_Schema_Readiness_Assessment_2026-08-07.md`
   - `handoffs/codex/2026-08-07/ACMP_Knowledge_Model_Data_Schema_Readiness_Result_2026-08-07.json`
   - `handoffs/chatgpt/2026-08-10/ACMP_Schema_Foundation_Reconciled_Decision_Proposal_2026-08-10.md`
   - `handoffs/chatgpt/2026-08-10/ACMP_Schema_Foundation_Decision_Approval_Record_2026-08-10.md`
   - `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Draft_2026-08-10.md`
   - `handoffs/chatgpt/2026-08-10/ACMP_Shared_Data_Schema_Specification_Approval_Record_2026-08-10.md`
6. Read all applicable instructions and authoritative documentation in ACMP before assessing integration.
7. Read all applicable instructions and enough tracked Kimbers Kreations governance, documentation, and repository structure to plan the pilot without reproducing sensitive or unnecessary content.

The approved 665-line shared Data Schema Specification and its approval record are the substantive schema-foundation authority for this planning task. The prior ACMP readiness assessment is evidence and context, not a substitute for current repository inspection. The ACMP repository retains authority over its own integration structure, generators, indexes, tests, and publication policy.

## 4. Repository-state rules

### 4.1 GACP

- Use the branch `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`.
- The starting branch tip must be the commit containing this handoff or a verified fast-forward descendant containing only already-authorized artifacts.
- Do not modify `main`.
- If unrelated local changes exist, preserve them and stop if the authorized result files cannot be created without overlap.

### 4.2 ACMP

- Expected remote baseline: `origin/main` at `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`.
- Fetch without merging or rebasing.
- If current `origin/main` differs, determine the commit relationship and report it. Stop before completing the proposal if the difference materially changes the approved authority or integration assumptions.
- Inspect only. Do not create a branch, edit files, stage, commit, or push.
- Preserve the unmanaged draft `docs/architecture/decisions/ACMP_System_Archetecture.md` and do not treat it as authority unless current ACMP governance explicitly changes that status.

### 4.3 Kimbers Kreations

- Fetch without merging or rebasing if safe within the existing local state.
- Determine and record the authoritative remote/default branch and inspected commit.
- Inspect only. Do not create a branch, edit files, stage, commit, or push.
- Do not publish raw customer data, credentials, secrets, personal data, or proprietary source content into the public GACP repository.
- Report repository structure, artifact classes, governance constraints, and pilot-relevant facts at the minimum detail needed for a sound plan.

## 5. Required analysis: ACMP integration proposal

Codex must determine and document:

1. The exact authoritative ACMP destination for the approved prose shared Data Schema Specification.
2. Whether integration can preserve the approved artifact as exact content or requires governed interpretation, and why.
3. Every proposed ACMP file that would be added or changed, including generator sources, managed outputs, indexes, status text, and validation fixtures.
4. The existing generator or documentation source-of-truth behavior and the exact commands required to list, generate, check, and prove idempotence.
5. The proposed human-readable integration effect, including any wording that cannot be adopted byte-for-byte.
6. The validation plan: UTF-8, line endings, final newline, Markdown structure, links, generator counts/listings/check mode, idempotence, repository tests, `git diff --check`, and exact changed-file scope as applicable.
7. Protected paths and existing owner work that the implementation phase must preserve.
8. Whether any current ACMP statement conflicts with or must be superseded by the approved baseline.
9. A dependency-ordered implementation sequence that integrates prose first and does not prematurely create machine schemas.
10. The exact later owner-review and publication gates required by ACMP and GACP.

Codex must not produce an uncommitted ACMP diff during this planning assignment. Proposed wording may be quoted only where necessary to expose a genuine conflict or interpretation; the report should otherwise identify changes by path, section, purpose, and authority.

## 6. Required analysis: minimum Kimbers Kreations ingestion plan

Codex must define the smallest honest implementation slice that would allow ACMP to perform a real governed ingestion of Kimbers Kreations as Source Artifacts. The plan must address:

1. The exact pilot input boundary: which repository content classes are candidates, excluded, deferred, or require special handling.
2. How Git identity, repository commit, file path, media type, size, exact bytes or content digest, acquisition time, and provenance will be represented.
3. How symlinks, binary files, generated files, large files, duplicate content, unsupported encodings, inaccessible content, deleted content, and Git metadata will be handled or explicitly deferred.
4. How secrets, credentials, personal data, customer information, and publication-sensitive content will be detected, excluded, quarantined, or stopped for review without falsely claiming complete detection.
5. The minimum ACMP machine-schema modules required for Source Artifact records and detached integrity evidence, explicitly separating this from later Extraction, Verification, Knowledge Object, Consumer Package, and RAG work.
6. The minimum ingestion runner behavior, command interface, configuration, deterministic output layout, idempotency expectations, and failure/partial-result behavior.
7. The minimum conformance fixtures and tests, including at least one normal text file, one exclusion, one unsupported or binary case, one duplicate or repeated run, and one integrity/provenance verification case when feasible.
8. The proposed pilot output location and whether outputs belong in ACMP, Kimbers Kreations, a separate private working area, or another governed store. Do not assume public Git is appropriate for ingested business content.
9. Exact success criteria for declaring the first raw governed ingestion complete.
10. The explicit boundary between this raw Source Artifact ingestion and a later RAG-ready business-knowledge pipeline.
11. The shortest dependency-ordered path from the current approved prose baseline to the first pilot run.
12. Risks, limitations, and rollback or safe-stop behavior.

The pilot plan should prefer a small representative subset before repository-wide ingestion unless repository evidence supports a safer equally bounded alternative.

## 7. Ambiguity and recommendation rules

Codex must resolve mechanical questions from repository evidence whenever possible. It must not ask the owner to restate retrievable facts.

For every unresolved issue that materially changes scope, data handling, architecture, or the next implementation authorization, the report must include:

- the exact question;
- why repository evidence cannot resolve it;
- two or three viable options;
- Codex's recommended default and concrete rationale;
- consequences of each option;
- whether the issue blocks the next implementation phase or can be safely deferred.

Do not inflate ordinary implementation choices into owner decisions. If no genuine owner decision remains, say so explicitly.

## 8. Required durable outputs

Codex must create and publish exactly these two new files on the authorized GACP branch:

1. `handoffs/codex/2026-08-10/ACMP_Integration_and_Kimbers_Kreations_Minimum_Ingestion_Plan_2026-08-10.md`
2. `handoffs/codex/2026-08-10/ACMP_Integration_and_Kimbers_Kreations_Minimum_Ingestion_Result_2026-08-10.json`

The Markdown plan must contain:

- an executive conclusion;
- verified repository and authority state;
- ACMP integration proposal;
- minimum Kimbers Kreations ingestion plan;
- proposed exact future change scope by repository and path;
- validation and conformance plan;
- risks, limitations, sensitive-data boundary, and stop conditions;
- unresolved owner decisions with recommendations;
- Codex's recommended next bounded implementation authorization;
- an explicit statement of what was not changed.

The JSON receipt must identify:

- protocol and receipt version;
- operation and handoff IDs;
- handoff path and containing commit;
- status: `PASS`, `BLOCKED`, or `INDETERMINATE`;
- verified repositories, branches, remotes, and inspected commits;
- exact published result paths, hashes, byte counts, and line counts where applicable;
- checks performed and their results;
- changed-file lists for every repository;
- exceptions and unresolved decisions;
- whether ACMP integration is ready for owner authorization;
- whether minimum-ingestion implementation is ready for owner authorization;
- confirmation that no ingestion was performed;
- next gate.

If the assessment is blocked, Codex must still publish the narrowest safe report and receipt allowed by this handoff, explaining the blocker without modifying ACMP or Kimbers Kreations.

## 9. Publication authorization and mechanics

The owner has authorized publication of the two result files in section 8 to the named isolated GACP branch as part of this bounded planning phase. Routine validation, exact staging, scoped commits, and a normal fast-forward push of only those files do not require another owner approval.

Before publication, Codex must:

1. Re-fetch the GACP remote.
2. Confirm the local branch can fast-forward normally and contains this handoff.
3. Validate that both result paths are new and no other path is staged.
4. Validate UTF-8, final newlines, JSON parseability, hashes, sizes, and line counts.
5. Inspect the staged file list and staged diff.
6. Commit with a narrow subject describing the planning result.
7. Push normally; never force-push.
8. Verify local and upstream tips match the result commit and the worktree/index return to the allowed clean state.

Codex may use the tracked GACP operational kit where it cleanly represents this cross-repository read-only assessment and bounded GACP result publication. If the runner cannot represent the cross-repository evidence sources without inventing authority or unsafe paths, Codex must follow the repository's manual governed path and document that limitation rather than weakening the checks.

## 10. Mandatory stop conditions

Stop and publish a `BLOCKED` or `INDETERMINATE` result, within the authorized result scope, if:

- the required GACP authority chain or this handoff cannot be verified;
- a required repository identity or remote cannot be verified;
- ACMP authority has materially diverged from the approved baseline;
- applicable repository instructions conflict with this handoff;
- unrelated changes prevent safe inspection or result publication;
- completing the analysis would require modifying ACMP or Kimbers Kreations;
- sensitive material would have to be published to support the report;
- an unexpected file outside the two result paths would need to change;
- result validation fails;
- the GACP push would not be a normal fast-forward;
- any action requires authority excluded by this handoff.

A governed stop is a valid result and must not be bypassed.

## 11. Completion and return

After publishing and verifying the result, Codex should return only a compact conversational receipt containing:

- status;
- GACP branch;
- result commit;
- the two result paths;
- whether ACMP or Kimbers Kreations changed;
- the next gate.

ChatGPT will retrieve the substantive result from Git, independently assess it, summarize the findings and recommendations for the owner, and present any genuine next decision before implementation is authorized.
