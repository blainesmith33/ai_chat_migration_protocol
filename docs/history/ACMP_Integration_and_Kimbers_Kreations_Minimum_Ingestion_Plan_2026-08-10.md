# ACMP integration and Kimbers Kreations minimum-ingestion plan

## 1. Executive conclusion

**Assessment status: PASS.** The approved ACMP shared Data Schema Specification can be integrated into ACMP without changing its approved bytes, and a bounded minimum Source Artifact ingestion implementation can be authorized next without authorizing an actual Kimbers Kreations ingestion.

The approved 665-line prose baseline belongs at `docs/specifications/data_schema.md`, not under `docs/schemas/`. The latter remains reserved for later machine-readable schemas. Exact-content adoption is possible for the prose baseline at SHA-256 `3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279`. Repository-specific interpretation is still required around it: ACMP needs a local adoption ADR, generator/index updates, and narrow status corrections because the exact artifact deliberately retains its pre-approval title, draft-era document-control text, and GACP path.

The smallest honest ingestion slice is a Git-commit-tree Source Artifact adapter, the shared machine-schema modules required by Source Artifact records, detached integrity bindings and validation reports, a private output store, and synthetic conformance fixtures. It must stop before Extraction, Verification, Knowledge Objects, Consumer Packages, or RAG work.

The current Kimbers Kreations tree is unusually favorable for a first pilot: it contains 32 tracked regular Markdown files at one pinned commit, 23 of which are empty placeholders, with no tracked symlinks, gitlinks, or binary files. That does not justify repository-wide ingestion. The recommended first real run is an exact three-file allowlist at commit `40257b66ab1639f1e577b30f2e6a226ff4036ee7`, after the owner separately approves those inputs, a private output/retention boundary, and the implementation.

No ACMP or Kimbers Kreations content was changed, and no ingestion was performed.

## 2. Verified repository and authority state

### 2.1 GACP

- Repository: `blainesmith33/governed_artifact_continuity_protocol`
- Configured remote: `https://github.com/blainesmith33/governed_artifact_continuity_protocol.git`
- Authorized branch: `gacp/acmp-schema-foundation-reconciliation-handoff-20260810`
- Handoff tip and inspected commit: `28104540224893fc9ccf573805e44b3916baf3d4`
- Handoff path: `handoffs/chatgpt/2026-08-10/ACMP_Kimbers_Kreations_Ingestion_Readiness_Planning_Handoff_2026-08-10.md`
- Starting local branch, upstream, and worktree/index were synchronized and clean.
- The handoff branch has eight commits not on current `origin/main` and is 26 commits behind current `origin/main`; this is expected isolated-branch history, not authority to merge or rebase.

The complete required authority chain was read from Git. Exact identity checks passed for the two approved substantive inputs:

| Artifact | Containing commit | Git blob | SHA-256 | Bytes | Lines |
| --- | --- | --- | --- | ---: | ---: |
| Reconciled D01-D18 proposal | `05f840b946c2eeac1c639974ab97227c043b60f1` | `110db9b88b29ace0a7de19893d7fe914c94c471d` | `12ae708951d8f50181e0964efc1048eac0224626cbd2ffa3534744325d588ba6` | 28,905 | 269 |
| Shared Data Schema Specification | `ecd799d97da80814fe8d940ebf59277c370219eb` | `7bafba087dc890a264b3c18bed01cfe008cf3c97` | `3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279` | 40,439 | 665 |

The approval records at `e8e6e7f481676cb1aa4d76536439173cb824203a` and `a704b3fbd8157a68e6b51cc592a1524376abd5cc` approve those exact artifacts and preserve the exclusions against direct ACMP modification, machine schemas, runtime work, RAG work, and merges unless separately authorized.

### 2.2 ACMP

- Repository: `blainesmith33/ai_chat_migration_protocol`
- Configured remote: `https://github.com/blainesmith33/ai_chat_migration_protocol.git`
- Checked-out branch and upstream: `main` and `origin/main`
- Local HEAD, fresh `origin/main`, and approved baseline: `884fa19c0ee5dec0ee9cb876d2e1fb3ec3d6f032`
- Ahead/behind: `0/0`
- Tracked and staged state: clean
- Local-only state: ten pre-existing untracked files under `movie_library_inventory/`; they were not read, changed, staged, cleaned, or treated as ACMP authority.
- No tracked `AGENTS.md` exists. `README.md`, all 21 generator-managed documents, the unmanaged-draft rule, and `scripts/bootstrap_acmp_docs.py` were inspected.

The generator reports 21 managed paths. `python3 scripts/bootstrap_acmp_docs.py --check` reports all 21 matching, zero missing, zero drifted, and zero written. The generator is the byte source of truth for those outputs: its exclusive `MANIFEST`, compressed document archive, and generated `_DOCS_INDEX` own the managed Markdown set. It has list, check, and generate modes but no supported command for adding a newly approved source document to the embedded archive.

The unmanaged `docs/architecture/decisions/ACMP_System_Archetecture.md` remains excluded from the manifest and non-authoritative. It must not be edited or brought under generator control during this work.

### 2.3 Kimbers Kreations

- Repository: `kimbers7076/kimbers_kreations`
- Configured remote: `git@github.com:kimbers7076/kimbers_kreations.git`
- Remote default branch: `main`, verified from Git remote HEAD
- Checked-out branch and upstream: `main` and `origin/main`
- Local HEAD and fresh `origin/main`: `40257b66ab1639f1e577b30f2e6a226ff4036ee7`
- Ahead/behind: `0/0`
- Worktree/index: clean
- No tracked `AGENTS.md` exists. Repository governance, directory standards, change control, AI governance, the phase roadmap, the initialization report, and the current tracked tree were inspected.

The pinned tree contains:

- 32 tracked entries, all regular mode `100644` Markdown blobs;
- 9 non-empty files and 23 zero-byte placeholders sharing the empty Git blob;
- 47,019 total tracked bytes, with the largest file 7,997 bytes;
- no tracked symlinks, gitlinks/submodules, `.gitattributes`, `.gitignore`, or `.gitmodules`;
- no non-UTF-8 tracked blob and no missing final newline among non-empty files.

The root repository's tracked tree does not contain the separately governed website component described by repository documentation. The pilot must not cross into a nested local checkout or infer its version from filesystem presence.

One Kimbers Kreations governance file contains a machine-specific repository-root declaration that does not match the inspected runtime location. This does not defeat Git identity or read-only planning, but future tooling must bind a verified runtime root and must not copy a machine path into public configuration or evidence.

## 3. ACMP integration proposal

### 3.1 Authoritative destination

The exact destination for the approved prose baseline should be:

`docs/specifications/data_schema.md`

This location follows ACMP's flat specification layout and avoids renumbering the established `01` through `08` files. It also preserves the approved section 18 boundary: `docs/schemas/` is for future machine schemas, not the prose semantic contract.

### 3.2 Exact content versus interpretation

The 40,439 approved bytes can and should be adopted exactly at the destination above. The implementation must prove that the generated destination has SHA-256 `3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279`, is 40,439 bytes and 665 lines, uses UTF-8 without BOM, and ends with LF.

Exact adoption alone is insufficient because the artifact intentionally retains historical text saying that it is a governed draft pending approval and names a proposed GACP path. Those bytes must not be silently edited. ACMP should add a repository-local adoption ADR and status/index wording that explains:

- the exact artifact is approved through its separate GACP approval record;
- the draft-era header is preserved for exact identity and provenance;
- the ACMP integration commit and later owner acceptance establish its repository-local status;
- machine schemas, subsystem contracts, implementation, and RAG remain unapproved unless separately authorized.

This companion wording is governed interpretation and requires owner review of the actual proposed diff before publication.

### 3.3 Proposed exact integration scope

The later ACMP integration branch should change only these paths:

| Path | Change | Purpose |
| --- | --- | --- |
| `scripts/bootstrap_acmp_docs.py` | modify | Add the exact specification and adoption ADR to `MANIFEST` and the embedded document archive; update `_DOCS_INDEX` and revised managed status text. |
| `docs/specifications/data_schema.md` | add, generated | Exact 40,439-byte approved prose baseline. |
| `docs/architecture/decisions/ADR-0009-shared-data-schema-baseline.md` | add, generated | Record repository-local adoption, exact artifact identity, authority, preserved header interpretation, machine-schema exclusions, and future gates. |
| `README.md` | modify, generated | Link the shared specification and state that the prose baseline is approved while machine schemas and implementation remain incomplete. |
| `docs/README.md` | modify, generated | Index the specification and ADR; replace the now-stale “required future work” claim with the exact approved/current boundary. |
| `docs/architecture/ACMP_System_Architecture.md` | modify, generated | Add the approved shared specification to related authoritative documents without claiming implementation. |
| `docs/architecture/ACMP_Technical_Architecture.md` | modify, generated | Replace claims that the Data Schema Specification remains future/incomplete; preserve the machine-schema and implementation gates. |
| `docs/specifications/01_protocol.md` | modify, generated | Link the approved shared contract and distinguish its canonical prose vocabulary from absent machine schemas and conformance fixtures. |
| `docs/specifications/08_roadmap.md` | modify, generated | Move the shared prose specification to completed specification work and retain subsystem contracts, machine schemas, security/retention, and implementation as future gated work. |

No other managed document needs a semantic change. In particular:

- ADR-0007 remains a valid historical readiness gate; its statement that the ADR itself did not create a schema remains true.
- The detailed Ingestion, Verification, Knowledge, Reference, Automation, and Packaging contracts remain future work despite the approved shared baseline.
- `VERSION` remains unchanged because the repository has no approved rule requiring a version bump for this documentation integration.
- `docs/schemas/` remains absent.
- The unmanaged misspelled draft remains untouched and outside the manifest.

### 3.4 Generator mechanics and exact commands

The implementation must update the generator source first. Direct edits to generated Markdown are not acceptable. Because the current generator has no archive-update command, the implementation must use a reviewable one-off mechanical procedure to:

1. decode the current `_DOCUMENT_ARCHIVE_B85` document map;
2. add the exact approved specification bytes and the owner-reviewed ADR/status changes;
3. update `MANIFEST` and `_DOCS_INDEX`;
4. normalize only newly interpreted ACMP-owned Markdown, never the approved exact artifact;
5. re-encode the archive deterministically;
6. inspect the complete human-readable generated diff.

Required repository commands after the generator source is updated are:

```text
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py --list
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/bootstrap_acmp_docs.py --check
git diff --check
```

The first generation produces the authorized managed outputs. The second must report every path matching and zero written, proving idempotence. `--check` must also report all manifest paths matching.

### 3.5 Human-readable integration effect

The integration changes current status, not the accepted architecture boundary:

- “The Data Schema Specification is required and incomplete” becomes “The exact shared prose Data Schema Specification baseline is approved and integrated.”
- Every changed status location must immediately add that machine schemas, subsystem contracts, conformance fixtures, and runtime implementation remain incomplete and separately gated.
- The canonical seven kinds, envelope vocabulary, UUIDv7 rules, detached integrity binding, selector rules, edge meanings, layered validation and related approved terms become linked ACMP authority.
- No wording may imply that schema validity is truth, source authorization, human approval, package fitness, or downstream acceptance.
- No wording may imply that a Source Artifact payload schema, Git adapter, Kimbers Kreations source authorization, Consumer Package, or RAG profile already exists.

### 3.6 Integration validation

The later integration must pass:

- exact approved artifact SHA-256, byte-count, line-count, UTF-8/no-BOM, LF and final-newline checks;
- generator manifest count and exact listing review;
- first generation and second-pass idempotence;
- generator check mode;
- link resolution for every managed Markdown link;
- one H1 per managed Markdown document, balanced fenced blocks, no tabs or trailing whitespace;
- Python syntax/AST validation for the generator without writing bytecode;
- repository-specific tests if any are added by that phase;
- protected-path hash checks for the unmanaged draft and all pre-existing local-only files;
- `git diff --check` and an exact staged path list matching section 3.3;
- re-fetch and fast-forward verification immediately before any authorized push.

### 3.7 Integration sequence and gates

1. Create an isolated ACMP integration branch at fresh `origin/main` only after owner authorization.
2. Import the exact approved artifact from Git and verify its identity before modifying the generator.
3. Draft ADR-0009 and the minimum status/index wording.
4. Update the generator source, generate managed outputs, and validate.
5. Present the complete uncommitted human-readable diff and exact-content hash evidence to the owner.
6. Obtain owner approval of the interpreted ACMP diff and publication scope.
7. Commit and push the isolated branch only; do not merge.
8. ChatGPT independently reviews the Git result and presents a separate merge/acceptance decision.

## 4. Minimum Kimbers Kreations Source Artifact ingestion plan

### 4.1 Pilot input boundary

The adapter must read the committed Git tree, not the worktree. The recommended pilot pins repository, commit, path, blob and expected SHA-256 for exactly these candidate inputs:

| Path | Git blob | Bytes | SHA-256 | Role |
| --- | --- | ---: | --- | --- |
| `README.md` | `e5efeb8c9b0029bdf3a10da8cd2e4b5fe6648e71` | 3,261 | `9db6a660142afb307aab042e9ad1ae6c21b483a58d92d388216d56119557d359` | ordinary non-empty Markdown Source Artifact |
| `ai/README.md` | `155b8303e6b4855c249db9e67752b50f3225a5d3` | 3,509 | `f53304c349be7277f394b9d5035bc03eff048054861e9be3f1d48896ce297292` | AI-governance source with explicit authority boundaries |
| `governance/REPOSITORY_GOVERNANCE.md` | `bc19fc3f613a6f329ee221c2485b0dc5eb84a28b` | 6,394 | `400fc1266a5ff951d2d1c5b2fb9d0df6f23097421cc79146989234ca283c1e2e` | repository-governance source and machine-path limitation case |

This allowlist is a recommendation, not authorization to ingest. A later owner approval must name the exact commit and paths.

Pilot exclusions and deferrals are:

- all `.git` metadata as content; only repository identity, commit, tree, blob, path and mode are provenance;
- all worktree-only, ignored, untracked and nested-repository content;
- the separately governed website component;
- the other six non-empty root documents, including historical website-comparison evidence and additional governance/roadmap material;
- all 23 empty placeholders, which are recorded in inventory as deferred empty sources rather than silently treated as knowledge;
- all future customer, payment, credential, secret, personal, legal-sensitive, production-export and uncontrolled binary content;
- all repository-wide ingestion, Extraction, Verification, Knowledge Object, Packaging and RAG processing.

### 4.2 Source identity and representation

Each Source Artifact record must contain or link the following minimum evidence:

| Evidence | Minimum representation |
| --- | --- |
| Repository identity | configured/fetched repository identity plus a normalized remote identity recorded without credentials |
| Repository version | exact 40-hex commit ID and tree ID; branch name is context, not immutable identity |
| Source location | exact Git path and file mode at the pinned commit |
| Source bytes | exact Git blob bytes retained only in the approved private store |
| Git identity | Git object format and blob ID as source-system evidence, not the ACMP integrity digest |
| ACMP integrity | detached SHA-256 binding with byte length, media type and exact ACMP `version_id` |
| Media type | conservative declared mapping, with `text/markdown; charset=utf-8` for verified pilot Markdown |
| Acquisition | processing timestamp, adapter/version, command/config version, actor/authority reference and outcome |
| Provenance | exact input repository/commit/tree/blob/path/mode, output record/version, operation ID and limitations |
| ACMP identity | UUIDv7 logical and exact-version IDs from the private store's collision-checked registry |

Paths, branch names, URLs and Git blob IDs must not substitute for ACMP logical or version IDs. Git SHA-1 is preserved as source identity evidence while SHA-256 binds the exact bytes independently.

For the first pinned commit, the private ID registry mints and persists UUIDv7 identifiers. A repeat run against the same repository identity, commit, path, blob, config and authority scope must resolve the existing idempotency key and reuse/verify the existing IDs rather than mint duplicates. Cross-commit logical identity is deferred; a future version must not reuse the logical ID merely because a path is the same.

### 4.3 Special-file and edge-case handling

| Case | Required minimum behavior |
| --- | --- |
| Symlink | Detect mode `120000`, never dereference, and return a quarantined/unsupported result containing only permitted metadata and the link-blob digest. A later profile may authorize a symlink artifact type. |
| Gitlink/submodule | Detect mode `160000`, do not recurse, and return an unsupported external-repository reference. |
| Binary | Detect conservatively before text decoding. Default to metadata-only quarantine; do not persist bytes unless the exact media class and private-store handling are authorized. |
| Generated file | Use explicit config/Git-attribute/governance evidence. If generation status is uncertain and material, mark indeterminate and stop for review rather than infer. |
| Large file | Enforce an owner-approved byte ceiling before retention; recommend 1 MiB for this pilot. Metadata may be recorded, but bytes above the limit are not retained without new authority. |
| Git LFS pointer | Treat the pointer as the tracked blob and the external object as unavailable unless separate LFS retrieval, integrity and authorization are approved. |
| Duplicate bytes | Preserve distinct path/version Source Artifact identities and provenance. Content-addressed storage may deduplicate bytes physically but must not collapse records. |
| Unsupported encoding | Preserve only authorized exact bytes in quarantine, record `unsupported` validation and encoding evidence, and do not transcode silently. |
| Inaccessible/missing path | Record an explicit failed or indeterminate acquisition; never fall back to another branch, commit or path. |
| Deleted content | Do not walk history in the minimum pilot. A missing path is not reconstructed; historical deletion requires a later retention-aware contract. |
| Empty file | Record as a deliberate empty source only if explicitly allowlisted; otherwise defer it. Empty content must not become an invented Knowledge Candidate. |
| Git metadata | Exclude `.git` contents. Record only the minimum commit/tree/blob/mode/remote facts required for provenance. |

The current pinned tree has no symlink, gitlink, binary or large-file instance. Those behaviors must therefore be proven with synthetic ACMP fixtures, not claimed from Kimbers Kreations evidence.

### 4.4 Sensitive-data boundary

The ingestion runner must use defense in depth:

1. exact positive path allowlist;
2. path/class deny rules before reading bytes;
3. size and file-mode checks;
4. byte classification and UTF-8 validation;
5. secret/credential and high-risk personal/customer/payment pattern screening in memory;
6. metadata-only quarantine on a finding, with no matched value in logs;
7. explicit human review before any quarantined bytes are retained or released;
8. a hard stop if any output destination is inside a public or unapproved Git repository.

Screening is risk reduction, not proof of absence. The result must say which checks ran, which classes they cover, and that unknown patterns may remain. It must never publish source excerpts, matched values, raw quarantine content, personal data, or local absolute paths to GACP.

### 4.5 Minimum prose contracts and machine-schema modules

Before runtime code, the implementation branch must define and obtain review of:

- a narrowed update to `docs/specifications/02_ingestion.md` for the Source Artifact payload, acquisition outcome and handoff boundary;
- `docs/specifications/adapters/git_repository_source.md` for commit-tree selection, modes, path/blob provenance, worktree exclusion, failure behavior and security boundary;
- the canonical schema-ID namespace and catalog rules selected at the owner gate.

The minimum JSON Schema Draft 2020-12 set is:

```text
docs/schemas/catalog.json
docs/schemas/acmp-envelope.schema.json
docs/schemas/acmp-identity.schema.json
docs/schemas/acmp-time-actor-authority.schema.json
docs/schemas/acmp-integrity-contract.schema.json
docs/schemas/acmp-citation-reference.schema.json
docs/schemas/acmp-lifecycle-lineage.schema.json
docs/schemas/acmp-provenance.schema.json
docs/schemas/acmp-disclosure.schema.json
docs/schemas/source-artifact.schema.json
docs/schemas/acmp-validation-report.schema.json
```

`acmp-citation-reference` is included only for exact source/version resolution and provenance links needed by Source Artifact records. It must not implement the later full Reference edge cardinality/cycle contract. Verification, Knowledge Candidate, Knowledge Object, Consumer Package and Workflow Execution schemas remain absent.

### 4.6 Minimum runner and repository scope

The recommended implementation is a small Python package using a pinned Python runtime, a locked JSON Schema Draft 2020-12 validator, standard-library Git subprocess calls, and no network access during ingestion after fetch.

Proposed implementation paths are:

```text
pyproject.toml
uv.lock
configs/ingestion/kimbers_kreations_pilot.json
src/acmp/__init__.py
src/acmp/validation.py
src/acmp/ingestion/__init__.py
src/acmp/ingestion/cli.py
src/acmp/ingestion/git_repository.py
src/acmp/ingestion/policy.py
src/acmp/ingestion/store.py
tests/test_schema_foundation.py
tests/test_git_source_ingestion.py
tests/fixtures/ingestion/normal.md
tests/fixtures/ingestion/excluded.txt
tests/fixtures/ingestion/binary.bin
tests/fixtures/ingestion/duplicate-a.md
tests/fixtures/ingestion/duplicate-b.md
```

The pilot config must be non-secret and must identify the expected repository identity, exact commit, three-file allowlist, expected Git blobs and SHA-256 values, deny patterns, size limit, media mappings, authorization reference, schema/profile versions and a symbolic private-output-root requirement. It must not embed local absolute paths or credentials.

The CLI contract should be:

```text
python -m acmp.ingestion.cli plan --config <config> --source-root <verified-root>
python -m acmp.ingestion.cli ingest --config <config> --source-root <verified-root> --output-root <private-root>
python -m acmp.ingestion.cli verify --run-manifest <private-root>/runs/<run-id>/manifest.json
```

`plan` performs repository/ref/path/mode/size/policy preflight without retaining content. `ingest` reads exact blobs through Git object commands, writes only to a newly created private run directory, and publishes a run manifest last. `verify` rehashes retained bytes and validates records, bindings, schemas and provenance without changing them.

### 4.7 Private output layout and idempotency

Outputs must not be written to ACMP, Kimbers Kreations, GACP, or another public repository. The recommended destination is an owner-approved private governed store outside all three Git worktrees, represented in public configuration only as `runtime-private-output-root`.

Minimum layout:

```text
runtime-private-output-root/
  registry/idempotency.jsonl
  registry/identities.jsonl
  objects/sha256/<digest>
  runs/<run-id>/manifest.json
  runs/<run-id>/records/<version-id>.json
  runs/<run-id>/integrity/<version-id>.json
  runs/<run-id>/validation/<version-id>.json
  runs/<run-id>/events.jsonl
  quarantine/<run-id>/metadata.jsonl
```

Writes must be create-new, same-filesystem temporary-then-atomic-rename operations with restrictive permissions. A failed run remains explicitly failed or partial and must not publish a success manifest. Raw quarantined bytes are not stored by default.

The idempotency key covers adapter/version, repository identity, exact commit/tree/path/blob, config digest, schema/profile versions and authority scope. A repeat in the same store must verify and return the existing immutable results plus a linked attempt event. Changed input, config, schema or authority creates a new scope. Exactly-once execution is not claimed.

### 4.8 Conformance fixtures and tests

The first implementation must prove at least:

- normal UTF-8 Markdown ingestion and exact byte retention;
- policy exclusion before retention;
- binary/unsupported metadata-only quarantine;
- symlink and gitlink non-dereference with synthetic repositories;
- large-file limit behavior;
- two paths with identical bytes retain separate Source Artifact records while sharing content storage only when allowed;
- repeated run in the same store is idempotent and reuses record identity;
- SHA-256 mismatch, Git blob mismatch and wrong commit fail closed;
- detached integrity binding covers the exact retained bytes, media type, byte count and `version_id`;
- provenance contains exact repository/commit/tree/blob/path/mode and adapter/config versions;
- source authorization is present and scoped; technical access alone fails the gate;
- validation layers distinguish passed, failed, indeterminate, unsupported and not evaluated;
- secret/PII screening logs categories and paths only, never matched values;
- no output is written inside a source or public Git worktree;
- interruption before final manifest yields a detectable partial run and safe rerun;
- no Extraction, Verification, Knowledge, Packaging or RAG object is emitted.

The three real pilot paths are not test fixtures and must never be copied into the ACMP test suite.

### 4.9 Success criteria for the first real raw ingestion

The first pilot is complete only when:

1. the owner has approved the exact repository, commit, three paths, authority scope, private output store and retention boundary;
2. ACMP prose integration, Source Artifact/Ingestion contract and required machine schemas are accepted for the pilot scope;
3. every preflight identity, blob, size, path, mode and digest matches the pinned evidence;
4. exactly three immutable Source Artifact records and detached integrity bindings are produced, with no extra source path retained;
5. exact bytes rehash to the approved SHA-256 values and Git provenance resolves to the pinned commit;
6. required representation, structural, Source Artifact semantic, integrity and provenance validation layers pass;
7. all unevaluated later layers are reported, not implied passed;
8. a repeat run in the same private store creates no duplicate authoritative record or raw byte object;
9. ACMP, Kimbers Kreations and GACP worktrees, indexes, branches and remotes remain unchanged by the run;
10. the public result contains only minimized metadata, validation status, limitations and the next gate;
11. no secret, customer, payment, personal or raw proprietary content is published;
12. the run stops for owner review before any Extraction or downstream processing.

### 4.10 Raw-ingestion versus RAG boundary

This phase preserves exact Source Artifacts and acquisition evidence only. It does not:

- extract facts or create Knowledge Candidates;
- evaluate or approve knowledge;
- create Knowledge Objects;
- chunk, embed or index content;
- produce a Consumer Package or RAG profile;
- authorize retrieval or business reliance;
- transfer governance to KGI or another consumer.

A later RAG-ready pipeline requires separately approved Extraction, Verification, Knowledge, Reference and Packaging contracts plus a RAG Consumer Package profile. Raw Source Artifact success is a prerequisite, not RAG readiness.

### 4.11 Shortest dependency-ordered path

1. Owner authorizes the exact ACMP prose integration proposal and interpreted companion wording.
2. Codex implements and validates that documentation integration on an isolated ACMP branch; owner reviews the actual diff; later merge is separately authorized.
3. Owner selects the schema-ID namespace and Python/validator toolchain, then authorizes the narrow Source Artifact/Ingestion contract, module set, runner and synthetic fixtures.
4. Codex implements machine schemas and conformance fixtures before runner behavior that depends on them.
5. Codex implements the Git adapter and private-store runner, then passes synthetic and disposable-repository tests.
6. ChatGPT independently reviews the Git implementation result; owner accepts or corrects it.
7. Owner separately approves the exact three-file Kimbers Kreations pilot, private store and retention rule.
8. Codex performs the real ingestion, validates and publishes only minimized GACP evidence, then stops before Extraction.

### 4.12 Rollback and safe stop

- Documentation/code implementation stays on isolated ACMP branches until separately merged; rollback is branch non-acceptance, not history rewriting.
- The runner validates all authority, identity and output boundaries before creating a run directory.
- On failure, it writes no success manifest and never edits source repositories.
- Partial private output remains isolated and explicitly marked; deletion requires the approved retention rule rather than ad hoc cleanup.
- A rerun never overwrites an immutable record; it verifies/reuses the idempotent result or creates a new scoped attempt.
- Any sensitive finding, identity mismatch, unsupported required schema/profile, integrity mismatch or unapproved destination stops the run.

## 5. Unresolved owner decisions and recommendations

Repository evidence resolves the integration destination, exact-content method, source commit and current tree facts. Four material choices remain for the next authorization.

### U1 — Implementation language and validator toolchain

**Question:** Which runtime and dependency policy may implement the first ACMP schemas and runner?

Repository evidence cannot resolve this because ACMP deliberately has no selected language, dependency manager or JSON Schema validator.

- **Option A — Python package, `uv` lock, pinned Draft 2020-12 validator (recommended).** Fits the existing Python generator, keeps the CLI small, locks dependencies and avoids inventing a partial validator. It adds `pyproject.toml` and `uv.lock` and requires dependency/security review.
- **Option B — system Python plus an externally installed validator.** Fewer repository files, but weaker reproducibility and hidden host dependency.
- **Option C — another implementation language/toolchain.** Viable only with a separate architecture/dependency proposal; largest scope and delay.

This blocks code implementation but not the ACMP prose integration.

### U2 — Canonical schema-ID namespace

**Question:** What stable absolute URI namespace will identify ACMP schemas and profiles?

The approved baseline requires storage-independent absolute URIs, but no owner-controlled namespace is recorded in Git.

- **Option A — owner-controlled HTTPS schema namespace (recommended if durable control is confirmed).** Familiar tooling and future resolvability; requires proof of durable namespace control and a catalog trust policy.
- **Option B — an owner-approved `tag:` URI namespace.** Storage-independent and usable offline without a new service; less familiar and still needs a precise authority/date convention.
- **Option C — GitHub/raw file URLs.** Easy initially but storage-coupled and mutable in ways the approved baseline warns against; not recommended.

This blocks machine-schema publication. It does not block prose integration.

### U3 — Exact real-pilot input scope

**Question:** Which Kimbers Kreations files may be retained as Source Artifacts in the first real run?

Planning authority permits inspection but not ingestion. Repository access is not source authorization.

- **Option A — the exact three-file allowlist in section 4.1 (recommended).** Small, representative, governance-focused and sufficient to prove path/blob/provenance behavior.
- **Option B — all nine non-empty tracked Markdown files.** Broader coverage but includes historical audit and additional governance material with no need for the first proof.
- **Option C — all 32 tracked files.** Adds 23 empty placeholders and unnecessary scope; not recommended.

This blocks the real pilot run but not implementation or synthetic tests.

### U4 — Private output and retention boundary

**Question:** Where may exact source bytes and records live, and for how long?

Kimbers Kreations governance prohibits uncontrolled sensitive/business data stores, while ACMP source preservation requires an authorized retained representation. No approved ACMP store or retention rule exists.

- **Option A — owner-designated private governed store outside all repositories, retained through owner review under an explicit pilot rule (recommended).** Best isolation and least publication risk; requires a concrete approved root, access controls, backup and post-review disposition.
- **Option B — an ignored ACMP `storage/` workspace.** Convenient but couples private artifacts to a public/project checkout and lacks current retention governance; not recommended for the first business pilot.
- **Option C — metadata-only run with no retained bytes.** Lowest custody risk but does not satisfy a genuine retained Source Artifact ingestion; suitable only for a dry run.

This blocks the real pilot run. Public Git is not a viable option.

No ordinary implementation detail beyond these four choices needs owner adjudication. Thresholds, log formatting, atomic file mechanics and fixture organization may be implemented within the approved scope and reviewed through tests and diff evidence.

## 6. Recommended next bounded implementation authorization

Authorize one ACMP-only implementation branch with two explicit internal gates:

1. **Documentation gate:** integrate the exact prose baseline and the nine-path scope in section 3.3, validate it, and stop for owner review of the actual uncommitted diff before commit/publication.
2. **Minimum-ingestion implementation gate:** after selecting U1 and U2, add only the Ingestion/Git-adapter prose contract, Source Artifact schema subset, private-store runner and synthetic fixtures listed in sections 4.5 and 4.6. Permit commits and isolated-branch publication after tests pass, but do not permit a real Kimbers Kreations run.

The later real pilot must remain a separate authorization resolving U3 and U4 and naming the exact commit, paths, private store and retention rule.

ACMP integration is ready for owner authorization. Minimum-ingestion implementation is ready for owner authorization if that decision selects U1 and U2. The actual Kimbers Kreations ingestion is not authorized or ready to execute until U3 and U4 are explicitly resolved and the implementation is accepted.

## 7. Validation, risks, limitations, and stop conditions

### Validation performed for this plan

- fetched all three repositories without merge or rebase;
- verified repository identities, remotes, branches, fresh remote tips, ahead/behind counts and worktree/index state;
- read the GACP bootstrap, workflow, operationalization assessment, readiness assessment/receipt, approved D01-D18 proposal and approval, approved 665-line shared specification and approval, and the governing handoff;
- verified the approved proposal/specification blobs, SHA-256 values, byte counts and line counts exactly;
- read all 21 ACMP generator-managed documents and applicable unmanaged/project material at the pinned ACMP commit;
- ran the ACMP generator manifest listing and read-only check successfully;
- inspected the generator source-of-truth behavior and current conflict/status statements;
- read applicable Kimbers Kreations governance and inspected the complete tracked tree without publishing source content;
- verified the Kimbers Kreations remote default branch and pinned commit;
- verified all 32 tracked Kimbers Kreations files are regular Markdown blobs, all validate as UTF-8, and every non-empty file has a final newline;
- verified the three recommended pilot files' Git blobs, byte counts and SHA-256 digests;
- confirmed no target-repository tracked or untracked content was modified.

### Material risks and limitations

- Secret/PII scanning cannot prove absence; the plan therefore uses an exact allowlist, private output and human stop gates.
- Kimbers Kreations governance is still Phase 2/in progress and records unresolved data-classification, retention, review and stewardship questions.
- The current source tree provides no real binary, symlink, gitlink or large-file case; those claims require synthetic fixtures.
- The generator's embedded compressed archive makes reviewed source updates mechanically delicate and lacks a supported archive-update command.
- The exact approved prose artifact retains draft-era wording. Editing it would violate exact identity; failing to add companion adoption/status wording would mislead readers.
- ACMP has no approved runtime, dependency manager, schema-ID namespace, machine schemas, storage implementation or retention policy.
- UUIDv7 prevents purely content-derived deterministic identity; idempotence needs an authorized persistent private registry.
- The public GACP result can prove planning and Git metadata, not the continued confidentiality or later availability of private pilot outputs.
- Complete GACP session-archive coverage remains unverified and is not claimed.

### Mandatory future stop conditions

Stop before implementation or ingestion if any approved artifact hash, repository identity, commit, path, blob, authority reference, schema/profile version, output-store boundary or sensitivity policy differs. Stop on unexpected target-repository changes, unsupported required extensions, integrity mismatch, possible secret/PII exposure, public-output routing, validation failure, non-fast-forward publication or any need to cross into Extraction/RAG scope.

## 8. Explicit statement of unchanged state

- ACMP was inspected only. No branch was created; no tracked or untracked file, index entry, commit, remote or `main` ref was changed.
- Kimbers Kreations was inspected only. No branch was created; no tracked or untracked file, index entry, commit, remote or `main` ref was changed.
- No source bytes were retained as ACMP artifacts, no private output store was created, and no ingestion occurred.
- No machine schema, subsystem contract, adapter, runner, fixture, Consumer Package or RAG artifact was created.
- GACP changes are limited to the two result paths authorized by the handoff.
