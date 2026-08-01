# ACMP Ingestion Specification

## Status

Authoritative conceptual boundary. Adapter contracts and serialized Source
Artifact schemas remain unapproved future work.

## Mission

Ingestion accepts any externally authorized knowledge-bearing source, retains
its source content immutably, records acquisition provenance created by
Ingestion, and exposes limitations to downstream capabilities.

## Authorization Boundary

Authorization comes from the user, organization, or applicable governance
policy. ACMP does not grant source authorization. Ingestion records available
authorization context and must not conceal when that context is missing,
uncertain, expired, or scope-limited.

## Adapter Boundary

Source-specific behavior belongs in adapters. Named integrations remain
adapter-based Roadmap candidates until individually approved; discussion does
not make a platform a Protocol dependency.

An adapter identifies its source and version when known, records unsupported or
malformed content, preserves source-specific information needed for review,
and does not embed extraction, verification, or packaging policy.

## Retained Source Artifacts

A Source Artifact is retained source content plus its available acquisition
context. Retained content is immutable. Corrections or replacements create
linked artifacts or versions rather than modifying the retained content.

If exact source content or metadata is unavailable, Ingestion records that
limitation. It must not infer fidelity, completeness, authorship, or authority.

## Retention-Policy Deletion

Deletion occurs only under an externally authorized retention policy. After a
deletion, ACMP retains only deletion-event metadata permitted by that policy.
The policy authority, scope, and known limitations are recorded when permitted.

## Provenance Responsibility

Ingestion records the provenance its acquisition and preservation operations
create, including known inputs, adapter and operation versions,
transformations, integrity activity, omissions, and warnings. Reference owns
durable identifiers, resolvable citations, cross-object lineage, and historical
relationships; it may index or normalize Ingestion provenance but cannot
silently replace it.

## Integrity Evidence

Where a stable byte representation exists, integrity evidence should identify
the representation and method evaluated. Integrity evidence supports change
detection; it does not prove truth, authorship, completeness, authorization, or
perfect provenance.

## Handoff Boundary

Ingestion ends when authorized source content and available acquisition context
are retained, limitations are visible, and the Source Artifact can be resolved
for Extraction. Specific fields, validation, persistence, and processing rules
remain subject to approved Ingestion contracts and schemas.
