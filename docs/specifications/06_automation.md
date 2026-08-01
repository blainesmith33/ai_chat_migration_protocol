# ACMP Automation

## Status

Placeholder. Automation architecture is not finalized in version `0.1.0`.

## Purpose

The future Automation subsystem will coordinate repeatable ACMP workflows
without changing protocol authority or bypassing human review.

## Anticipated Scope

Future design may address:

- workflow automation across ingestion, extraction, verification, and
  packaging;
- migration pipelines for bounded source collections;
- scheduled integrity, extraction, or package-generation processes;
- retries, checkpoints, idempotency, and failure recovery;
- future orchestration across local or distributed workers;
- execution records, observability, and approval gates.

## Boundary

Automation coordinates approved work. It does not approve knowledge, invent
missing facts, own the Knowledge Model, or grant itself external access.

No workflow engine, scheduler, queue, deployment model, or automation schema
is selected by this placeholder.
