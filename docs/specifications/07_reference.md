# ACMP Reference Specification

## Status

Authoritative conceptual boundary. Identifier syntax, persistence, resolution,
validation, and serialized schemas remain future approved work.

## Purpose

Reference provides durable identity, resolvable citations, cross-object lineage
links, and historical relationships across ACMP.

## Ownership Boundary

Originating subsystems record provenance created by their operations. Reference
owns:

- durable identifiers for shared objects;
- resolvable citations to source regions and related evidence;
- cross-object lineage links;
- relationships across correction, replacement, versioning, exclusion,
  supersession, reprocessing, selection, and handoff history.

Reference owns resolvable ACMP citations, ACMP cross-object lineage, and ACMP
historical relationships. It may record externally reported handoff or
lifecycle events as evidence, but it does not create, mutate, resolve, or
govern identifiers, records, or retained representations owned by a receiving
system.

Reference may index or normalize originating provenance for resolution and
cross-object use. It cannot silently replace the originating record, invent
missing lineage, or turn uncertain provenance into a stronger claim.

Protocol defines consistency requirements between originating provenance and
Reference. Subsystem-specific provenance fields, states, validation, and
processing remain in their originating specifications.

## Lineage Transparency

Reference supports recording all known inputs, transformations, versions,
verification activity, human decisions, and package-selection context. Missing,
inaccessible, deleted-under-policy, or uncertain lineage remains explicitly
visible within the metadata that applicable policy permits.

A resolvable reference proves neither truth nor authorization. Human decisions
and source-authorization context remain distinct.

## Source and Historical Relationships

Corrections and replacements link to retained Source Artifacts or versions
without changing retained content. Policy deletion preserves only permitted
deletion-event metadata. Exclusions and supersession remain distinct historical
relationships rather than silent removal.

## Package Relationships

Each Consumer Package has its own identity and links to its type, intended
consumer, selection scope, selected inputs, decisions, transformations,
manifest, limitations, and handoff context. Independently requested packages
need not share an identity or be produced together.

## Boundary

Reference is not an alternate source store, Knowledge Model, Verification
authority, or Packaging owner. Detailed identifier, citation, lifecycle,
compatibility, and resolution contracts require approved shared schemas before
dependent implementation.
