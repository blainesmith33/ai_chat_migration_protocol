# ACMP Technical Architecture

## Status

Initial technical direction for ACMP version `0.1.0`. Technology selection,
schema design, and implementation are intentionally deferred.

## Modular Architecture

ACMP is organized as a modular system whose protocol responsibilities remain
separable:

- ingestion adapters;
- source preservation;
- extraction engines;
- verification workflows;
- knowledge transformation;
- reference and lineage services;
- automation and orchestration;
- package generation.

Subsystems should communicate through explicit, versioned contracts rather
than shared undocumented state. Provider and storage details belong behind
interfaces so the protocol core can be tested independently.

## Local-First Approach

The initial direction is local-first:

- source preservation and migration work can run without a hosted control
  plane;
- users retain custody of source artifacts and intermediate results;
- processing state can be inspected and backed up locally;
- network access is explicit and limited to configured adapters or AI
  providers;
- a local workflow remains viable even if future hosted services exist.

Local-first does not mean single-user forever. It defines a deployable
baseline and a data-custody boundary.

## Technology Direction

Technology choices must support:

- deterministic serialization and hashing;
- durable local storage;
- versioned schema evolution;
- streaming or incremental processing for large sources;
- isolated provider adapters;
- testable workflow boundaries;
- exportable packages and manifests;
- operation on common developer workstations.

No programming language, database engine, framework, message system, or
deployment platform is selected by this document. Material selections
require later ADRs.

## Conceptual Storage Model

ACMP requires logically distinct storage areas:

| Storage area | Purpose |
| --- | --- |
| Source | Preserved source artifacts and acquisition metadata |
| Candidate | Extracted knowledge candidates and extraction context |
| Verification | Evidence, review state, conflicts, and human decisions |
| Knowledge | Verified migration knowledge in the future Knowledge Model |
| Reference | Identity, lineage, and cross-record references |
| Package | Generated manifests and consumer-specific outputs |
| Operations | Workflow state, logs, diagnostics, and audit events |

Logical separation does not require separate databases. Physical layout,
schemas, retention, indexing, and transaction boundaries remain undecided.
Original artifacts and derived records must not be conflated.

## AI Provider Abstraction

AI-assisted extraction must use provider adapters. The protocol core should
receive a normalized request/response record that can identify:

- provider and model version;
- prompt or extraction-rule version;
- input artifact references;
- generated candidate output;
- provider metadata needed for reproducibility and review;
- errors, refusals, and incomplete results.

Provider output is unverified. Changing providers or models must not erase
the lineage of earlier runs.

## Security and Data Handling Direction

The future implementation must support data minimization, explicit network
boundaries, secret isolation, access control appropriate to local data, and
safe handling of potentially sensitive source conversations. Migration
packages must not include material solely because it was ingested.

Concrete threat models and security controls require dedicated design work.

## Future Deployment Model

The architecture should permit progressive deployment without changing the
protocol concepts:

1. local command-line or desktop-oriented processing;
2. local service mode for repeatable workflows;
3. team deployment with shared review and storage;
4. optional distributed workers or hosted integrations.

These are compatibility targets, not a committed delivery plan. A future
deployment must preserve local export, lineage, human authority, and
provider independence.

## Related Documents

- [System Architecture](ACMP_System_Architecture.md)
- [Protocol](../specifications/01_protocol.md)
- [Roadmap](../specifications/08_roadmap.md)
- [ADR-0001: Repository Structure](decisions/ADR-0001-repository-structure.md)
