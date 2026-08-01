# ACMP Ingestion Specification

## Status

Initial conceptual specification. Adapter contracts and artifact schemas are
not yet defined.

## Ingestion Mission

Ingestion acquires knowledge-bearing material, preserves it without silent
transformation, records its origin and acquisition context, and makes it
available to downstream extraction through a platform-independent boundary.

## Source Adapters

Source-specific behavior belongs in adapters. An adapter may handle an AI
conversation export, document collection, structured archive, API, or other
approved source.

An adapter is responsible for:

- detecting or declaring source format and version;
- reading source data without modifying it;
- reporting unsupported or malformed content;
- mapping source metadata into a normalized acquisition boundary;
- preserving source-specific information needed for later inspection;
- recording adapter and execution versions.

Adapters must not embed extraction, verification, or target packaging policy.

## Source Preservation

Preservation occurs before semantic extraction. The preserved representation
must be sufficient to:

- reproduce or inspect the material received;
- distinguish original bytes from normalized derivatives;
- detect accidental changes;
- support reprocessing with future extraction rules;
- retain attachments or related components when authorized.

If an exact source representation is unavailable, the limitation must be
recorded rather than concealed.

## Source Artifacts

A Source Artifact is the protocol concept for preserved input material and
its acquisition context. It may represent one file, one logical export, one
attachment, or another bounded source unit.

This definition does not establish a database table or final serialized
schema.

## Metadata Capture

Ingestion should capture, when available and authorized:

- source system and export format;
- source-provided identifiers;
- acquisition method and timestamp;
- adapter and protocol version;
- content type, size, and encoding information;
- parent-child or attachment relationships;
- source-provided timestamps and actors;
- warnings, omissions, and parsing limitations.

Missing metadata remains missing; adapters must not invent it.

## Hashing and Integrity

Ingestion must compute a documented content hash for preserved bytes where a
stable byte representation exists. Hash records identify the algorithm and
the exact representation hashed.

Hashes provide integrity and duplicate-detection evidence. They do not prove
truth, authorship, completeness, or authority.

## Platform Independence

The protocol core consumes normalized Source Artifacts rather than native
platform APIs. Platform identifiers and metadata remain available through
references, but downstream subsystems must not require one provider's export
shape.

## Ingestion Boundary

Ingestion ends when source material and acquisition metadata are preserved,
integrity evidence is recorded, and the artifact is available for extraction.
Semantic claims and approval decisions belong to later subsystems.
