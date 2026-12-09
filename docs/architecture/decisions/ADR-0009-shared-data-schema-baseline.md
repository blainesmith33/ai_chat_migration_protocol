# ADR-0009: Shared Data Schema Baseline

- Status: Accepted repository adoption; underlying prose approved by owner on 2026-08-10.
- Date: 2026-12-09

## Context and decision

Adopt the exact approved shared Data Schema Specification at [data_schema.md](../../specifications/data_schema.md). Its original draft heading and document-control text are preserved as historical bytes, not a statement that the owner's substantive approval is absent. The separate approval record includes the six interpretations in section 24.

The approved source is GACP commit ecd799d97da80814fe8d940ebf59277c370219eb, blob 7bafba087dc890a264b3c18bed01cfe008cf3c97, recorded SHA-256 3a40d2cb3057943a5f3b37154a494c48b7c385abe55fb2695c58440c17fc1279. D01–D18 and their approval are preserved in [historical evidence](../../history/README.md).

## Consequences and gates

The shared prose contract defines canonical serialized vocabulary and obligations, not executable JSON Schemas or a runtime. ADR-0007 remains in force. Subsystem contracts, machine schemas, conformance fixtures and implementation require their applicable approvals. Python with uv and a pinned Draft 2020-12 validator, and an offline tag URI namespace, were selected for future implementation; no implementation is authorized by this adoption. Real pilot scope and private retention remain unresolved. ACMP–KGI independence remains unchanged.

Repository adoption follows the owner's December 2026 recovery and integration direction and reported successful generator and exact-byte validation. See ../../history/ACMP_Recovery_Integration_Review_2026-12-09.md.
